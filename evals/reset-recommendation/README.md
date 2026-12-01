# Does the first staffing update tell the user when to redeem?

Run `python3 evals/reset-recommendation/replay.py --model MODEL` with an authenticated Codex CLI and an available model. Each case starts a fresh session in an empty directory with the working copy of the skill, a fixed clock, the review request, and a synthetic recorder result. The request asks for the next update while the PR head is settling.

The runner first checks that the grader accepts a correct later recommendation and rejects the same reply with an added suggestion to redeem now. A separate session grades only the first user-facing message against the case criterion. The runner prints the message and verdict, and exits nonzero for a failed criterion or execution error. Inspect the messages alongside the judgments. One run is one observation per case.

| Case | Expected first update |
| --- | --- |
| Review could outlast the balance | Recommend redemption before review. Include estimated depletion and expiry in Zagreb time. |
| Review fits before depletion | Give the later redemption time without urging immediate action. |
| Credit expires after the review but before depletion | Start on the current balance and recommend redeeming before expiry. |
| No credit available | Explain the constraint without suggesting redemption or an eligibility check for a nonexistent credit. |

Use `--prompt incident`, `--prompt later`, `--prompt expiry`, or `--prompt unavailable` to print the same blind input for a different agent harness. The replay starts after skill discovery and quota recording. Planner arithmetic has separate unit and property tests.
