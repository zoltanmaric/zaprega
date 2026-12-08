"""Check the current PR description and reviews using read-only GitHub metadata."""

from dataclasses import dataclass
from enum import Enum
from typing import NamedTuple

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[3] / ".apm/skills/pull-request/references/pull_request_template.md"


class ReviewState(Enum):
    APPROVED = "APPROVED"
    CHANGES_REQUESTED = "CHANGES_REQUESTED"
    DISMISSED = "DISMISSED"
    COMMENTED = "COMMENTED"
    PENDING = "PENDING"


@dataclass(frozen=True)
class PullRequest:
    author_id: int
    head_sha: str
    body: str

    @classmethod
    def from_api(cls, value: object) -> "PullRequest":
        match value:
            case {"user": {"id": int(author)}, "head": {"sha": str(sha)}, "body": (str() | None) as body} if type(author) is int and author > 0 and sha:
                return cls(author, sha, body or "")
        raise ValueError("Invalid GitHub PR author, head SHA or body")


@dataclass(frozen=True)
class Review:
    id: int
    author_id: int | None
    state: ReviewState
    commit: str | None
    associated_reviewer: bool
    body: str

    @classmethod
    def from_api(cls, value: object) -> "Review":
        match value:
            case {"id": int(review_id), "user": user, "state": str(state),
                  "commit_id": (str() | None) as commit, "author_association": str(association),
                  "body": (str() | None) as body} if type(review_id) is int and review_id > 0:
                match user:
                    case {"id": int(author)} if type(author) is int and author > 0:
                        author_id = author
                    case None:
                        author_id = None
                    case _:
                        raise ValueError("Invalid GitHub review author")
                return cls(review_id, author_id, ReviewState(state), commit,
                           association in ("OWNER", "MEMBER", "COLLABORATOR"), body or "")
        raise ValueError("Invalid GitHub review fields")


def review_pages(value: object) -> list[Review]:
    if not isinstance(value, list) or not all(isinstance(page, list) for page in value):
        raise ValueError("Expected paginated GitHub review arrays")
    return [Review.from_api(record) for page in value for record in page]


class ChecklistResult(NamedTuple):
    issues: list[str]
    reviewer_copy: str


def sections(body: str) -> dict[str, str]:
    body = re.sub(r"<!--.*?(?:-->|$)", "", body.replace("\r\n", "\n"), flags=re.S)
    parts = re.split(r"^#{1,3} (.+?) *$", body, flags=re.M)
    headings = parts[1::2]
    return {name: value.strip() for name, value in zip(headings, parts[2::2])
            if headings.count(name) == 1 and re.match(r"[1-8]\. ", name)}


def evaluate(pr: PullRequest, reviews: list[Review]) -> ChecklistResult:
    prompts = sections(TEMPLATE.read_text())
    answers = sections(pr.body)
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
    for review in sorted(reviews, key=lambda item: item.id):
        if review.author_id is not None and review.state in (ReviewState.APPROVED, ReviewState.CHANGES_REQUESTED, ReviewState.DISMISSED):
            latest[review.author_id] = review
    for reviewer, review in latest.items():
        if (reviewer == pr.author_id or review.state != ReviewState.APPROVED
                or review.commit != pr.head_sha
                or not review.associated_reviewer):
            continue
        lines = review.body.splitlines()
        if digest in lines and all(lines.count(box.replace("[ ]", "[x]")) == 1
                                   and box not in lines for box in boxes):
            break
    else:
        issues.append("Missing independent approval accepting all eight current answers on this head")
    return ChecklistResult(issues, "\n".join([digest, "", *boxes]))


def api(path: str, *options: str) -> object:
    return json.loads(subprocess.check_output(["gh", "api", *options, path]))


def main() -> None:
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    match event:
        case {"pull_request": {"number": int(number)}} if type(number) is int and number > 0:
            path = f'repos/{os.environ["GITHUB_REPOSITORY"]}/pulls/{number}'
        case _:
            raise ValueError("Expected a GitHub pull request number")
    pr = PullRequest.from_api(api(path))
    pages = api(path + "/reviews?per_page=100", "--paginate", "--slurp")
    issues, checklist = evaluate(pr, review_pages(pages))
    summary = "\n".join(issues or ["All eight answers accepted."])
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as out:
        print(summary, "\n\nReviewer copy\n\n```markdown\n" + checklist + "\n```", file=out)
    print(summary)
    raise SystemExit(bool(issues))


if __name__ == "__main__":
    main()
