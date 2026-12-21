# Wiki memory across projects

An agent can finish a task successfully and still leave the next session unable to recover what it learned. Zaprega uses an owning topic for the result, a digest for the inspected evidence, an index for discovery and a dated log for changes in understanding. The distinction matters in practice. One trial produced a perfectly usable digest that no concept page linked to. A grader that accepted any citation to the digest missed the failure. [Migration trials](sources/wiki-adoption-trials.md)

## What the admission trials exposed

A paper about drying ink yielded no finding about responsive layout, but one screening answer still created a digest. The [replay grader](../evals/wiki-checkout/README.md) also checks that an unadopted dashboard idea stays out of project memory. The [wiki skill](../.apm/skills/llm-wiki/SKILL.md) owns the admission criteria. [Observed failures and controls](sources/wiki-adoption-trials.md)

## Where to look and write

A consuming repository has two sources of memory. Its local wiki owns project facts and exceptions. The installed Zaprega wiki owns shared knowledge, including harness design and other principles useful across projects. Reading both from disk keeps a consumer session aligned with its installed dependency. Cross-wiki citations open the shared page on GitHub at the resolved commit. This makes the citation useful to someone who has never installed the package. Within a vault, relative links preserve navigation in Obsidian. [Shared skill](../.apm/skills/llm-wiki/SKILL.md) · [Package and lockfile](harness-distribution.md)

A clean Git status can hide commits made after a PR closed. The [checkout instructions](../.apm/instructions/checkout-ownership.instructions.md) distinguish those commits from a [local copy of finished work](sources/rule-provenance.md#reusing-a-checkout-after-a-pr). An open Obsidian vault can point to a different copy of a note. The wiki skill links the reply to the checkout that received the edit. [Migration trials](sources/wiki-adoption-trials.md)

## What an index entry tells a reader

A reader looking for token costs should be able to find the comparison in
[Wiki recall trials](sources/wiki-adoption-trials.md#qmd-versus-ripgrep)
even if they have never heard of QMD. The [catalog](index.md) names both the
question and the tools. [Indexing decision](sources/rule-provenance.md#descriptive-wiki-indexes)

Before shortening an index, check what the reader would lose. Keep terms
that [distinguish nearby pages](sources/wiki-adoption-trials.md#distinguishing-related-pages) and reveal secondary topics. In the
[index length trial](sources/wiki-adoption-trials.md#index-length-and-answer-quality),
the longest indexes yielded the same answer quality as the originals.
Total input rose while uncached input fell. Measure answer quality and
whole-task cost before treating fewer words as an improvement.

## Where new Zaprega knowledge goes

The [wiki skill](../.apm/skills/llm-wiki/SKILL.md) handles routine findings. It loads its [ingestion guide](../.apm/skills/llm-wiki/references/ingestion.md) for an ingestion, revisit or review. Tool knowledge answers two questions. What can the tool do? How should an agent choose and apply its features? A short section on the task page can answer the second question. In the [Kedro trials](sources/rule-provenance.md#choosing-between-built-in-approaches), agents could explain tags yet miss the author’s comparison of grouping options. The [pipeline design note](knowledge/kedro/pipelines.md#how-to-design-a-kedro-project) puts the comparison where agents choose a workflow boundary. The first design answer shows what they find before anyone asks for the manual.

A [literature digest](literature/cidr-2021-lakehouse-paper.md) covers one document. A [knowledge folder](knowledge/AGENTS.md) teaches one cohesive body of work, such as a manual or a substantial article. Its examples and implementation checks explain that source on its own terms. A [guide](guides/mlops/index.md) combines sources to answer a practical question and links back to each for the reasoning. [Local trials](sources/wiki-adoption-trials.md) and [rule provenance](sources/rule-provenance.md) stay separate from external literature.

The [CatBoost guide](knowledge/catboost/index.md) illustrates the distinction
between a source and a question. A reader asking why validation loss can
beat training loss needs the [category calculation](knowledge/catboost/categorical-features.md)
and a way to [check for leakage](knowledge/catboost/validation.md).
Those answers draw on different chapters of one manual.

[Karpathy’s LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
describes an ingestion that updates several linked concepts. The graph
makes missing connections visible. Page count alone says little about
whether a reader can follow the explanation.
[Layout decision](sources/rule-provenance.md#layout-for-zaprega-knowledge-ingestions)

## How to test recall

The recall replay starts a new session and asks it to recover a finding from a previous task. The dual-wiki case puts a shared fact and a local receipt in separate vaults. Its grader checks where the stored note and the reply actually link. A separate screening case detects unwanted writes even when the answer is correct. [Behavioral eval](../evals/wiki-checkout/README.md)

### Finding the passage

Keep the Markdown index and ripgrep as the default for wiki recall. In the
[QMD comparison](sources/wiki-adoption-trials.md#qmd-versus-ripgrep), the
search engine found the right page for every question, yet one answer missed
the decisive paragraph. Check whether the cited lines answer each part of
the question. A page hit alone would have scored both workflows equally.
