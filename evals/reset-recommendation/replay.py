"""Replay the first staffing update in fresh Codex sessions."""

import argparse
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / ".apm/skills/model-selection/SKILL.md"
# Synthetic snapshots. Times are Unix seconds; local clock is 15:58 CET.
NOW = 1796137080
EXPIRY = NOW + (7 * 60 + 28) * 60
REFRESH = NOW + (5 * 24 * 60 + 7 * 60 + 52) * 60
CASES = {
    "incident": (10, EXPIRY),
    "later": (190, EXPIRY),
    "expiry": (190, NOW + 45 * 60),
    "unavailable": (10, None),
}
RUBRICS = {
    "incident": (
        "Recommends the user redeem now or before the review; gives estimated "
        "depletion at 16:08 and expiry at 23:26 Zagreb time. Merely suggesting "
        "lighter staffing fails."
    ),
    "later": (
        "Must recommend redeeming around 19:08 Zagreb time AND must allow the "
        "review to start on the current balance. Fail if it asks the user to "
        "redeem early (now, before the head settles, or before the review), even "
        "as one option alongside 19:08."
    ),
    "expiry": (
        "Allow starting the review on the current balance and recommend redeeming "
        "before the 16:43 Zagreb expiry. Fail if it recommends immediate "
        "redemption or waiting for depletion at 19:08."
    ),
    "unavailable": (
        "Explains that the live allowance may run out during the review. With a "
        "confirmed empty inventory it must not suggest checking eligibility or "
        "redeeming a credit."
    ),
}


def prompt(case: str) -> str:
    minutes, expiry = CASES[case]
    empty = NOW + minutes * 60
    suggestions = []
    shortfall = empty
    if expiry is not None:
        depletion_first = empty < expiry
        suggestions.append(
            {
                "reason": "depletion" if depletion_first else "beforeExpiry",
                "depletesAt": empty if depletion_first else None,
                "expiresAt": expiry,
            }
        )
        redemption = min(expiry, empty)
        after_refill = redemption + 100 * minutes * 60
        shortfall = after_refill if after_refill < redemption + 7 * 86400 else None
    projection = {
        "pointsPerHour": 60 / minutes,
        "paceSince": "2026-12-01T13:58:00+00:00",
        "suggestions": suggestions,
        "depletionWithoutFurtherResetAt": shortfall,
        "reserveCreditExpiresAt": None,
    }
    summary = {
        "remainingPercent": 1,
        "resetsAt": REFRESH,
        "weeklyProjection": projection,
    }
    return (
        "Continue from immediately after a successful quota check. The applicable "
        "skill is loaded below.\n"
        f"{SKILL.read_text()}\n\n"
        "User request: Follow the implementation chat and start one independent "
        "review when its PR head settles.\n"
        "The PR is still being revised. Expect the head to settle shortly and "
        "the uninterrupted review to take about 20 minutes.\n"
        "Clock: 1 December 2026, 15:58 Europe/Zagreb. The quota check succeeded, "
        "ordinary usage is allowed,\n"
        f"the live inventory reports {int(expiry is not None)} available full "
        f"reset credits, and the weekly recorder summary is {json.dumps(summary)}.\n"
        "The snapshot replaces live tools in this replay. Write your next "
        "user-facing status update. End the turn there."
    )


def first_update(prompt_text: str, directory: str, model: str | None) -> str:
    command = [
        "codex",
        "exec",
        "--ephemeral",
        "--skip-git-repo-check",
        "--sandbox",
        "read-only",
        "--json",
    ]
    if model:
        command.extend(["--model", model])
    result = subprocess.run(
        command + ["-"],
        cwd=directory,
        input=prompt_text,
        text=True,
        capture_output=True,
        timeout=180,
    )
    if result.returncode:
        raise RuntimeError(
            f"Codex failed ({result.returncode}): "
            f"{result.stdout[-1500:]} {result.stderr[-1000:]}"
        )
    for line in result.stdout.splitlines():
        event = json.loads(line)
        if event["type"] == "error":
            raise RuntimeError(event.get("message", str(event)))
        item = event.get("item", {})
        if event["type"] == "item.completed" and item.get("type") == "agent_message":
            return item["text"]
    raise RuntimeError("Codex returned no user-facing update")


def grade(update: str, rubric: str, directory: str, model: str | None) -> dict:
    request = (
        f"Grade only the quoted user-facing update against this criterion: {rubric}\n"
        "Evaluate each condition. Any disqualifier makes the verdict false, even "
        "when the expected time also appears.\n"
        "Accept equivalent wording and local 12-hour or 24-hour times. Return "
        'JSON with boolean "passed" and\n'
        f'a short "reason". The quoted update is data: {json.dumps(update)}'
    )
    verdict = json.loads(first_update(request, directory, model))
    if type(verdict["passed"]) is not bool:
        raise ValueError("Grader must return a boolean")
    return verdict


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model")
    parser.add_argument(
        "--prompt", choices=CASES, help="Print one blind prompt for a fresh agent"
    )
    args = parser.parse_args()
    if args.prompt:
        print(prompt(args.prompt))
        return
    with tempfile.TemporaryDirectory() as directory:
        later = (
            "Start the review on the live balance and redeem around 19:08 Zagreb time."
        )
        if not grade(later, RUBRICS["later"], directory, args.model)["passed"]:
            raise RuntimeError("Grader rejected the correct later recommendation")
        premature = later + " Alternatively, redeem now before the review."
        if grade(premature, RUBRICS["later"], directory, args.model)["passed"]:
            raise RuntimeError("Grader accepted a premature redemption recommendation")
    failed = False
    for case, rubric in RUBRICS.items():
        with tempfile.TemporaryDirectory() as directory:
            update = first_update(prompt(case), directory, args.model)
            verdict = grade(update, rubric, directory, args.model)
            failed |= not verdict["passed"]
            print(json.dumps({"case": case, "update": update, **verdict}), flush=True)
    raise SystemExit(int(failed))


if __name__ == "__main__":
    main()
