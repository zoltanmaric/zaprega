"""Check the current PR description and reviews using read-only GitHub metadata."""

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[3] / ".apm/skills/pull-request/references/pull_request_template.md"


def sections(body: str) -> dict[str, str]:
    body = re.sub(r"<!--.*?(?:-->|$)", "", body.replace("\r\n", "\n"), flags=re.S)
    parts = re.split(r"^#{1,3} (.+?) *$", body, flags=re.M)
    headings = parts[1::2]
    return {name: value.strip() for name, value in zip(headings, parts[2::2])
            if headings.count(name) == 1 and re.match(r"[1-8]\. ", name)}


def evaluate(pr: dict, reviews: list[dict]) -> tuple[list[str], str]:
    prompts = sections(TEMPLATE.read_text())
    answers = sections(pr["body"] or "")
    issues = []
    for heading, prompt in prompts.items():
        question = prompt.split("\n\n", 1)[0]
        paragraphs = answers.get(heading, "").split("\n\n", 1)
        if paragraphs[0] != question:
            issues.append("Restore the visible question above the answer for " + heading)
        response = paragraphs[1] if len(paragraphs) == 2 else ""
        lines = [line.strip() for line in response.splitlines()
                 if line.strip() and line.strip() not in prompt.splitlines()]
        if heading.startswith("1. "):
            rows = [line.strip("|").split("|") for line in lines if line.startswith("|")]
            if not any(len(row) == 3 and all(cell.strip(" -:") for cell in row)
                       and row[0].strip().lower() not in ("rule or principle and source",)
                       for row in rows):
                issues.append("Missing populated rule row")
        elif not lines:
            issues.append("Missing answer for " + heading)
    payload = json.dumps([answers.get(h, "") for h in prompts], ensure_ascii=False)
    digest = "Answers SHA-256 " + hashlib.sha256(payload.encode()).hexdigest()
    boxes = ["- [ ] " + heading for heading in prompts]
    latest = {}
    for review in sorted(reviews, key=lambda item: item["id"]):
        if review["state"] in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[review["user"]["id"]] = review
    for reviewer, review in latest.items():
        if (reviewer == pr["user"]["id"] or review["state"] != "APPROVED"
                or review["commit_id"] != pr["head"]["sha"]
                or review["author_association"] not in ("OWNER", "MEMBER", "COLLABORATOR")):
            continue
        lines = (review["body"] or "").splitlines()
        if digest in lines and all(lines.count(box.replace("[ ]", "[x]")) == 1
                                   and box not in lines for box in boxes):
            break
    else:
        issues.append("Missing independent approval accepting all eight current answers on this head")
    return issues, "\n".join([digest, "", *boxes])


def api(path: str, *options: str) -> object:
    return json.loads(subprocess.check_output(["gh", "api", *options, path]))


def main() -> None:
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    path = f'repos/{os.environ["GITHUB_REPOSITORY"]}/pulls/{event["pull_request"]["number"]}'
    pr = api(path)
    pages = api(path + "/reviews?per_page=100", "--paginate", "--slurp")
    issues, checklist = evaluate(pr, [review for page in pages for review in page])
    summary = "\n".join(issues or ["All eight answers accepted."])
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as out:
        print(summary, "\n\nReviewer copy\n\n```markdown\n" + checklist + "\n```", file=out)
    print(summary)
    raise SystemExit(bool(issues))


if __name__ == "__main__":
    main()
