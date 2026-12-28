import unittest

from check import (
    TEMPLATE,
    PullRequest,
    Review,
    ReviewState,
    evaluate,
    review_pages,
    sections,
)


def from_payloads(pr: object, reviews: list[object]) -> tuple[list[str], str]:
    return evaluate(PullRequest.from_api(pr), review_pages([reviews]))


class ChecklistTests(unittest.TestCase):
    def test_github_boundary(self) -> None:
        pr = {"user": {"id": 1}, "head": {"sha": "abc"}, "body": None}
        self.assertEqual(PullRequest.from_api(pr), PullRequest("abc", ""))
        with self.assertRaises(ValueError):
            PullRequest.from_api(pr | {"head": {"sha": False}})
        record = {
            "user": {"id": 2},
            "state": "APPROVED",
            "id": 3,
            "author_association": "MEMBER",
            "commit_id": "abc",
            "body": None,
        }
        self.assertEqual(
            review_pages([[], [record]]), [Review(3, ReviewState.APPROVED, "abc", "")]
        )
        for invalid_id in (0, -1, True, "3"):
            with self.subTest(review_id=invalid_id), self.assertRaises(ValueError):
                review_pages([[record | {"id": invalid_id}]])
        for malformed in (
            [record],
            [[record | {"state": "unknown"}]],
            [[record | {"body": 1}]],
        ):
            with self.assertRaises(ValueError):
                review_pages(malformed)

    def test_review_lifecycle(self) -> None:
        headings = sections(TEMPLATE.read_text())
        self.assertIn("10. Reaping", headings)
        answers = [
            f"### {h}\n\n"
            + headings[h]
            + "\n\n"
            + (
                "| public scope | callers | no departure |"
                if h == "2. Harness attestation"
                else "Outside this operation."
            )
            for h in headings
        ]
        pr = {"user": {"id": 1}, "head": {"sha": "abc"}, "body": "\n".join(answers)}
        issues, boxes = from_payloads(pr, [])
        self.assertTrue(issues)
        self.assertIn("- [ ] 1. Fission and ownership", boxes.splitlines())
        stale = pr["body"].replace(
            headings["1. Fission and ownership"],
            "> Should this pull request be fissioned?",
        )
        self.assertIn(
            "Restore the visible question above the answer for "
            "1. Fission and ownership",
            from_payloads(pr | {"body": stale}, [])[0],
        )
        missing = pr["body"].replace("Outside this operation.", "", 1)
        self.assertIn(
            "Missing answer for 1. Fission and ownership",
            from_payloads(pr | {"body": missing}, [])[0],
        )
        empty = pr["body"].replace("| public scope | callers | no departure |", "")
        self.assertIn(
            "Missing populated rule row", from_payloads(pr | {"body": empty}, [])[0]
        )
        review = {
            "user": {"id": 2},
            "state": "APPROVED",
            "commit_id": "abc",
            "id": 1,
            "author_association": "MEMBER",
            "body": boxes.replace("[ ]", "[x]"),
        }
        self.assertFalse(from_payloads(pr, [review])[0])
        same_account = review | {
            "user": pr["user"],
            "author_association": "NONE",
            "state": "COMMENTED",
        }
        self.assertFalse(from_payloads(pr, [same_account])[0])
        for body in (
            "Checklist verdict: changes requested",
            same_account["body"].replace("[x]", "[ ]", 1),
        ):
            self.assertTrue(
                from_payloads(
                    pr, [same_account, same_account | {"id": 2, "body": body}]
                )[0]
            )
        self.assertTrue(
            from_payloads(pr, [same_account | {"commit_id": "previous"}])[0]
        )
        self.assertTrue(
            from_payloads(pr | {"body": pr["body"] + " Updated."}, [same_account])[0]
        )
        self.assertFalse(
            from_payloads(
                pr, [same_account, same_account | {"id": 2, "body": "Thanks"}]
            )[0]
        )
        for heading, prompt in headings.items():
            question = prompt.split("\n\n", 1)[0]
            stripped = pr["body"].replace(question, "", 1)
            self.assertIn(
                "Restore the visible question above the answer for " + heading,
                from_payloads(pr | {"body": stripped}, [review])[0],
            )
        for change in (
            {"body": review["body"].replace("[x]", "[ ]", 1)},
            {"state": "DISMISSED"},
            {"commit_id": "previous"},
        ):
            self.assertTrue(from_payloads(pr, [review | change])[0])
        self.assertTrue(
            from_payloads(pr | {"body": pr["body"] + " Updated."}, [review])[0]
        )
        self.assertGreaterEqual(
            len(from_payloads(pr | {"body": TEMPLATE.read_text()}, [])[0]),
            len(headings),
        )


class StatusTests(unittest.TestCase):
    def test_publishes_pending_then_failure_under_one_check_name(self) -> None:
        import json
        from pathlib import Path
        from tempfile import TemporaryDirectory
        from unittest.mock import patch
        from check import main

        sha = "a" * 40
        with TemporaryDirectory() as directory:
            event = Path(directory) / "event.json"
            environment = {
                "PUBLISH_REVIEW_STATUS": "true",
                "GITHUB_EVENT_PATH": str(event),
                "GITHUB_STEP_SUMMARY": str(Path(directory) / "summary"),
                "GITHUB_SERVER_URL": "https://github.com",
                "GITHUB_REPOSITORY": "owner/repo",
                "GITHUB_RUN_ID": "42",
            }
            pr = {"head": {"sha": sha}, "body": ""}
            for number in (10, 11):
                event.write_text(
                    json.dumps({"pull_request": {"number": number, "head": pr["head"]}})
                )
                with (
                    patch.dict("os.environ", environment),
                    patch(
                        "check.api",
                        side_effect=[{}, pr, [], pr, {}],
                    ) as api,
                ):
                    main()
                pending, read, _, _, failure = api.call_args_list
                self.assertEqual(read.args, (f"repos/owner/repo/pulls/{number}",))
                for call, state in ((pending, "pending"), (failure, "failure")):
                    endpoint, *options = call.args
                    self.assertEqual(endpoint, f"repos/owner/repo/statuses/{sha}")
                    self.assertIn("context=review-checklist", options)
                    self.assertIn(f"state={state}", options)

            with (
                patch.dict("os.environ", environment),
                patch(
                    "check.api",
                    side_effect=[{}, RuntimeError("request failed")],
                ) as api,
                self.assertRaises(RuntimeError),
            ):
                main()
            self.assertIn("state=pending", api.call_args_list[0].args)
            self.assertEqual(api.call_count, 2)

            with (
                patch.dict(
                    "os.environ", environment | {"PUBLISH_REVIEW_STATUS": "tru"}
                ),
                patch("check.api") as api,
            ):
                with self.assertRaisesRegex(ValueError, "publish-status"):
                    main()
                api.assert_not_called()
