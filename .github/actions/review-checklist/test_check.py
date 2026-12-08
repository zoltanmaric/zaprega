import unittest

from check import TEMPLATE, PullRequest, Review, ReviewState, evaluate, review_pages, sections


def from_payloads(pr: object, reviews: list[object]) -> tuple[list[str], str]:
    return evaluate(PullRequest.from_api(pr), review_pages([reviews]))


class ChecklistTests(unittest.TestCase):
    def test_github_boundary(self) -> None:
        pr = {"user": {"id": 1}, "head": {"sha": "abc"}, "body": None}
        self.assertEqual(PullRequest.from_api(pr), PullRequest("abc", ""))
        with self.assertRaises(ValueError):
            PullRequest.from_api(pr | {"head": {"sha": False}})
        record = {"user": {"id": 2}, "state": "APPROVED", "id": 3,
                  "author_association": "MEMBER", "commit_id": "abc", "body": None}
        self.assertEqual(review_pages([[], [record]]), [Review(3, ReviewState.APPROVED, "abc", "")])
        for invalid_id in (0, -1, True, "3"):
            with self.subTest(review_id=invalid_id), self.assertRaises(ValueError):
                review_pages([[record | {"id": invalid_id}]])
        for malformed in ([record], [[record | {"state": "unknown"}]], [[record | {"body": 1}]]):
            with self.assertRaises(ValueError):
                review_pages(malformed)

    def test_review_lifecycle(self) -> None:
        headings = sections(TEMPLATE.read_text())
        self.assertEqual(len(headings), 8)
        answers = [f"### {h}\n\n" + headings[h] + "\n\n" + ("| public scope | callers | no departure |" if i == 0 else "Outside this operation.")
                   for i, h in enumerate(headings)]
        pr = {"user": {"id": 1}, "head": {"sha": "abc"}, "body": "\n".join(answers)}
        issues, boxes = from_payloads(pr, [])
        self.assertTrue(issues)
        review = {"user": {"id": 2}, "state": "APPROVED", "commit_id": "abc", "id": 1,
                  "author_association": "MEMBER", "body": boxes.replace("[ ]", "[x]")}
        self.assertFalse(from_payloads(pr, [review])[0])
        same_account = review | {"user": pr["user"], "author_association": "NONE", "state": "COMMENTED"}
        self.assertFalse(from_payloads(pr, [same_account])[0])
        for body in ("Checklist verdict: changes requested", same_account["body"].replace("[x]", "[ ]", 1)):
            self.assertTrue(from_payloads(pr, [same_account, same_account | {"id": 2, "body": body}])[0])
        self.assertTrue(from_payloads(pr, [same_account | {"commit_id": "previous"}])[0])
        self.assertTrue(from_payloads(pr | {"body": pr["body"] + " Updated."}, [same_account])[0])
        self.assertFalse(from_payloads(pr, [same_account, same_account | {"id": 2, "body": "Thanks"}])[0])
        for heading, prompt in headings.items():
            question = prompt.split("\n\n", 1)[0]
            stripped = pr["body"].replace(question, "", 1)
            self.assertIn("Restore the visible question above the answer for " + heading,
                          from_payloads(pr | {"body": stripped}, [review])[0])
        for change in ({"body": review["body"].replace("[x]", "[ ]", 1)},
                       {"state": "DISMISSED"}, {"commit_id": "previous"}):
            self.assertTrue(from_payloads(pr, [review | change])[0])
        self.assertTrue(from_payloads(pr | {"body": pr["body"] + " Updated."}, [review])[0])
        self.assertGreaterEqual(len(from_payloads(pr | {"body": TEMPLATE.read_text()}, [])[0]), 8)


class StatusTests(unittest.TestCase):
    def test_publishes_both_verdicts_to_the_same_head_status(self) -> None:
        from unittest.mock import patch
        from check import ChecklistResult, publish_status

        environment = {"GITHUB_SERVER_URL": "https://github.com", "GITHUB_RUN_ID": "42"}
        with patch.dict("os.environ", environment), patch("check.api") as api:
            for issues, state in ((["Missing sign-off"], "failure"), ([], "success")):
                with self.subTest(state=state):
                    publish_status("owner/repo", "head-sha", ChecklistResult(issues, ""))
                    endpoint, *options = api.call_args.args
                    self.assertEqual(endpoint, "repos/owner/repo/statuses/head-sha")
                    self.assertIn("context=review-checklist", options)
                    self.assertIn(f"state={state}", options)
                    self.assertIn("target_url=https://github.com/owner/repo/actions/runs/42", options)
