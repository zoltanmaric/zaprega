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

## Index length and answer quality

On 15 December 2026 we compared the original indexes, the first rewrite
using [Zaprega PR #49](https://github.com/zoltanmaric/zaprega/pull/49)
and the rewrite after review. Only the indexes changed. Six fresh agents
each read one root index and answered eight questions in one wiki. They
could search and read pages freely. We checked their answers against the
cited passages.

| Version | Words across nine indexes | Correct answers | Total input tokens | Uncached input tokens | Elapsed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 2,837 | 16/16 | 325,010 | 26,881 | 70 s |
| First rewrite | 7,179 | 16/16 | 353,219 | 26,361 | 71 s |
| After review | 7,358 | 16/16 | 342,789 | 22,267 | 73 s |

Word counts include Markdown and nested indexes readers could skip.
Tokens and time sum the two local Codex sessions per version, including
startup and repeated context. Uncached input subtracts cache hits.
The [QMD trial](#qmd-versus-ripgrep) excluded startup from its token counts.

In a separate index-only test on the same questions, readers chose a
correct page first 31/32 times with the original indexes and 28/32 after
review. With search available, both versions yielded complete answers.
One run per wiki and version cannot isolate the effect of length from
wording, search choices or caching. The questions specified what to find.
They did not test whether agents discover unstated constraints.

## Distinguishing related pages

On 15 December 2026 two fresh writers independently rewrote the same
20-page sample across five indexes. One used [the earlier skill](https://github.com/zoltanmaric/zaprega/blob/d8fd7b98a3bce2f2c0b30fe16cdd7d5fd3b67215/.apm/skills/llm-wiki/SKILL.md).
The other used the revised guidance in [PR #49](https://github.com/zoltanmaric/zaprega/pull/49).
Both covered all five indexes and retained the original page links.

For 12 deliberately difficult questions, two reviewers saw four versions
of the target entry in random order. Both found a distinctive clue to the
requested evidence in 0 original entries, 7 entries from the reviewed PRs,
8 fresh rewrites with the earlier skill and 10 with the revision. A broad
topic match counted as insufficient. Only the revised writer mentioned
truncated downloads. Both writers kept S3 but omitted what the two write
events prove. The [reviewed entry](https://github.com/zoltanmaric/coppersushi/blob/0dedcc15a456767856d990076c027624feee4d8d/coppersushi-wiki/index.md#price-forecasting)
covers that distinction.

This measured clues in selected entries. Readers could still infer the
right page from a title. One writer per version cannot establish how often
the change helps, or whether it improves final answers.
