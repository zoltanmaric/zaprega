import unittest

from check import TEMPLATE, evaluate, sections


class ChecklistTests(unittest.TestCase):
    def test_review_lifecycle(self) -> None:
        headings = sections(TEMPLATE.read_text())
        self.assertEqual(len(headings), 8)
        answers = [f"### {h}\n\n" + headings[h] + "\n\n" + ("| public scope | callers | no departure |" if i == 0 else "Outside this operation.")
                   for i, h in enumerate(headings)]
        pr = {"user": {"id": 1}, "head": {"sha": "abc"}, "body": "\n".join(answers)}
        issues, boxes = evaluate(pr, [])
        self.assertTrue(issues)
        review = {"user": {"id": 2}, "state": "APPROVED", "commit_id": "abc", "id": 1,
                  "author_association": "MEMBER", "body": boxes.replace("[ ]", "[x]")}
        self.assertFalse(evaluate(pr, [review])[0])
        for heading, prompt in headings.items():
            question = prompt.split("\n\n", 1)[0]
            stripped = pr["body"].replace(question, "", 1)
            self.assertIn("Restore the visible question above the answer for " + heading,
                          evaluate(pr | {"body": stripped}, [review])[0])
        for change in ({"body": review["body"].replace("[x]", "[ ]", 1)}, {"user": pr["user"]},
                       {"state": "DISMISSED"}, {"commit_id": "previous"}):
            self.assertTrue(evaluate(pr, [review | change])[0])
        self.assertTrue(evaluate(pr | {"body": pr["body"] + " Updated."}, [review])[0])
        self.assertGreaterEqual(len(evaluate(pr | {"body": TEMPLATE.read_text()}, [])[0]), 8)
