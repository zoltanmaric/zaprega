# Wiki recall trials

## Installed wiki and deletion replays

Zaprega’s first wiki PR exercised ordinary factual questions, user decisions, and screening a source about ink drying for a responsive-layout claim. A factual answer could cite a digest while leaving the owning topic disconnected. A screening answer could correctly reject the claim and still create a digest. The revised grader inspected both the answer and the checkout, including the topic-to-digest link, catalog coverage, history and worktree selection. At package revision `ec07e00`, all 26 synthetic checks passed after capacity retries. Consumer results varied, including a relative chat citation and an extra worktree. The comparison used Codex for behavior and verified Claude’s skill discovery on disk. [Zaprega PR #1](https://github.com/zoltanmaric/zaprega/pull/1)

See the [Copper Sushi adoption digest](copper-sushi-adoption.md) for the follow-up on the consumer branch.

## QMD versus ripgrep

On 15 December 2026 two fresh GPT-6.3 Astra agents answered the same ten
questions across two local wiki snapshots. Six questions came from earlier
trials and four were new. Each agent could search three times and inspect
three candidate notes per question. The QMD agent used the
[2.9.0 agent guide](https://github.com/tobi/qmd/blob/v2.9.0/skills/qmd/SKILL.md),
collection descriptions, intent, keywords, a paraphrase, a hypothetical
answer and targeted line reads. All ten searches reranked 24–30 passages.

| Workflow | Complete answers | Uncached input tokens after startup | Elapsed |
| --- | ---: | ---: | ---: |
| Full Markdown indexes and ripgrep | 10/10 | 17,021 | 34 s |
| QMD with prebuilt indexes | 9/10 | 19,872 | 170 s |

Both agents answered all four new questions. QMD returned the relevant page
in the first five results every time. Asked what two storage events establish,
it surfaced the [forecast note near line 8](https://github.com/zoltanmaric/coppersushi/blob/f31abf3c333eff5c5b5537a0f493afa80b7faccc/coppersushi-wiki/price-forecasting/forecast-infrastructure.md#L8).
The agent read through line 54. [Line 67](https://github.com/zoltanmaric/coppersushi/blob/f31abf3c333eff5c5b5537a0f493afa80b7faccc/coppersushi-wiki/price-forecasting/forecast-infrastructure.md#L67)
distinguishes completed raw and validated writes from collector receipt and
downstream use. The ripgrep agent found that distinction.

These are end-to-end session measurements from one run per workflow.
Token counts exclude the first model call and cached input. Elapsed time
includes tool calls and permission checks. The trial leaves performance on
larger collections and repository-wide search open.
