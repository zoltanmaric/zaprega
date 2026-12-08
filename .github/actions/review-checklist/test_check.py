import unittest

from check import TEMPLATE, PullRequest, Review, ReviewState, evaluate, review_pages, sections


def from_payloads(pr: object, reviews: list[object]) -> tuple[list[str], str]:
    return evaluate(PullRequest.from_api(pr), review_pages([reviews]))


class ChecklistTests(unittest.TestCase):
    def test_github_boundary(self) -> None:
        pr = {"user": {"id": 1}, "head": {"sha": "abc"}, "body": None}
        self.assertEqual(PullRequest.from_api(pr), PullRequest(1, "abc", ""))
        with self.assertRaises(ValueError):
            PullRequest.from_api(pr | {"user": {"id": True}})
        record = {"user": {"id": 2}, "state": "APPROVED", "id": 3,
                  "author_association": "MEMBER", "commit_id": "abc", "body": None}
        self.assertEqual(review_pages([[], [record]]), [Review(3, 2, ReviewState.APPROVED, "abc", True, "")])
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
        for heading, prompt in headings.items():
            question = prompt.split("\n\n", 1)[0]
            stripped = pr["body"].replace(question, "", 1)
            self.assertIn("Restore the visible question above the answer for " + heading,
                          from_payloads(pr | {"body": stripped}, [review])[0])
        for change in ({"body": review["body"].replace("[x]", "[ ]", 1)}, {"user": pr["user"]},
                       {"state": "DISMISSED"}, {"commit_id": "previous"}):
            self.assertTrue(from_payloads(pr, [review | change])[0])
        self.assertTrue(from_payloads(pr | {"body": pr["body"] + " Updated."}, [review])[0])
        self.assertGreaterEqual(len(from_payloads(pr | {"body": TEMPLATE.read_text()}, [])[0]), 8)
