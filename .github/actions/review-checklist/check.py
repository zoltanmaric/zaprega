"""Check the current PR description and reviews using GitHub metadata."""

from dataclasses import dataclass
from enum import Enum
from typing import Literal, NamedTuple

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

TEMPLATE = (
    Path(__file__).resolve().parents[3]
    / ".apm/skills/pull-request/references/pull_request_template.md"
)


class ReviewState(Enum):
    APPROVED = "APPROVED"
    CHANGES_REQUESTED = "CHANGES_REQUESTED"
    DISMISSED = "DISMISSED"
    COMMENTED = "COMMENTED"
    PENDING = "PENDING"


@dataclass(frozen=True)
class PullRequest:
    head_sha: str
    body: str

    @classmethod
    def from_api(cls, value: object) -> "PullRequest":
        match value:
            case {"head": {"sha": str(sha)}, "body": (str() | None) as body} if sha:
                return cls(sha, body or "")
        raise ValueError("Invalid GitHub PR head SHA or body")


@dataclass(frozen=True)
class Review:
    id: int
    state: ReviewState
    commit: str | None
    body: str

    @classmethod
    def from_api(cls, value: object) -> "Review":
        match value:
            case {
                "id": int(review_id),
                "state": str(state),
                "commit_id": (str() | None) as commit,
                "body": (str() | None) as body,
            } if type(review_id) is int and review_id > 0:
                return cls(review_id, ReviewState(state), commit, body or "")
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
    return {
        name: value.strip()
        for name, value in zip(headings, parts[2::2])
        if headings.count(name) == 1 and re.match(r"[1-9][0-9]*\. ", name)
    }


def evaluate(pr: PullRequest, reviews: list[Review]) -> ChecklistResult:
    prompts = sections(TEMPLATE.read_text())
    answers = sections(pr.body)
    issues = []
    for heading, prompt in prompts.items():
        question = prompt.split("\n\n", 1)[0]
        paragraphs = answers.get(heading, "").split("\n\n", 1)
        if paragraphs[0] != question:
            issues.append(
                "Restore the visible question above the answer for " + heading
            )
        response = paragraphs[1] if len(paragraphs) == 2 else ""
        lines = [
            line.strip()
            for line in response.splitlines()
            if line.strip() and line.strip() not in prompt.splitlines()
        ]
        if heading.partition(". ")[2] == "Harness attestation":
            rows = [
                line.strip("|").split("|") for line in lines if line.startswith("|")
            ]
            if not any(
                len(row) == 3
                and all(cell.strip(" -:") for cell in row)
                and row[0].strip().lower() not in ("rule or principle and source",)
                for row in rows
            ):
                issues.append("Missing populated rule row")
        elif not lines:
            issues.append("Missing answer for " + heading)
    payload = json.dumps([answers.get(h, "") for h in prompts], ensure_ascii=False)
    digest = "Answers SHA-256 " + hashlib.sha256(payload.encode()).hexdigest()
    boxes = ["- [ ] " + heading for heading in prompts]
    accept = "Checklist verdict: accept"
    concerns = "Checklist verdict: changes requested"
    accepted = False
    for review in sorted(reviews, key=lambda item: item.id, reverse=True):
        if review.commit != pr.head_sha or review.state == ReviewState.PENDING:
            continue
        lines = review.body.splitlines()
        if (
            review.state == ReviewState.COMMENTED
            and accept not in lines
            and concerns not in lines
        ):
            continue
        accepted = (
            review.state in (ReviewState.APPROVED, ReviewState.COMMENTED)
            and concerns not in lines
            and digest in lines
            and all(
                lines.count(box.replace("[ ]", "[x]")) == 1 and box not in lines
                for box in boxes
            )
        )
        break
    if not accepted:
        issues.append(
            "Missing checklist sign-off accepting all current answers on this head"
        )
    return ChecklistResult(issues, "\n".join([accept, digest, "", *boxes]))


def api(path: str, *options: str) -> object:
    return json.loads(subprocess.check_output(["gh", "api", *options, path]))


def publish_status(
    repo: str, head_sha: str, state: Literal["pending", "failure", "success"]
) -> None:
    description = {
        "pending": "Evaluating the current answers and reviews.",
        "failure": "Checklist needs attention.",
        "success": "All answers accepted.",
    }[state]
    run_url = (
        f"{os.environ['GITHUB_SERVER_URL']}/{repo}/actions/runs/"
        f"{os.environ['GITHUB_RUN_ID']}"
    )
    api(
        f"repos/{repo}/statuses/{head_sha}",
        "--method",
        "POST",
        # One name lets branch rules refer to this check across PRs. We expect two
        # open PRs to share a head SHA very rarely. If they do, both show the
        # latest verdict.
        "-f",
        "context=review-checklist",
        "-f",
        f"state={state}",
        "-f",
        f"description={description}",
        "-f",
        f"target_url={run_url}",
    )


def main() -> None:
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    repo = os.environ["GITHUB_REPOSITORY"]
    match event:
        case {"pull_request": {"number": int(number)}} if (
            type(number) is int and number > 0
        ):
            path = f"repos/{repo}/pulls/{number}"
        case _:
            raise ValueError("Expected a GitHub pull request number")
    mode = os.environ.get("PUBLISH_REVIEW_STATUS", "false")
    if mode not in ("true", "false"):
        raise ValueError("publish-status must be true or false")
    status_mode = mode == "true"
    if status_mode:
        event_head = event["pull_request"].get("head", {}).get("sha")
        if not isinstance(event_head, str) or not re.fullmatch(
            r"[a-f0-9]{40}", event_head
        ):
            raise ValueError("Expected the GitHub pull request head SHA")
        publish_status(repo, event_head, "pending")

    pr = PullRequest.from_api(api(path))
    if status_mode and pr.head_sha != event_head:
        print(
            "The pull request head changed. Its current event will report the verdict."
        )
        return
    pages = api(path + "/reviews?per_page=100", "--paginate", "--slurp")
    result = evaluate(pr, review_pages(pages))
    issues, checklist = result
    summary = "\n".join(issues or ["All answers accepted."])
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a") as out:
        print(
            summary,
            "\n\nReviewer copy\n\n```markdown\n" + checklist + "\n```",
            file=out,
        )
    print(summary)
    if status_mode:
        if PullRequest.from_api(api(path)) != pr:
            print(
                "The pull request changed during evaluation. Its current event will "
                "report the verdict."
            )
            return
        publish_status(repo, pr.head_sha, "failure" if issues else "success")
    else:
        raise SystemExit(bool(issues))


if __name__ == "__main__":
    main()
