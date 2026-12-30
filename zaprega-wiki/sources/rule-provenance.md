# Tracing rules to evidence

Copper Sushi’s provenance record distinguishes observed incidents, repeated incidents and explicitly requested defaults. One deployment repair corrected a live configuration while leaving the template stale. The project documented the reconciliation procedure in the existing runbook. Repeated wiki writes into an occupied checkout led to a standing checkout rule, with a recorded limitation: an apparently clean checkout can acquire a concurrent writer after the status check. These examples show why a rule’s evidence, owner, and residual failure matter when another consumer adopts or deletes it. The record is a project account of the incidents. It contains no frequency estimate for other repositories. [Provenance record at the adoption revision](https://github.com/zoltanmaric/coppersushi/blob/85a673874511434b68876c15b65addeaa7e79a09/coppersushi-wiki/rule-provenance.md)

## Reusing a checkout after a PR

On 2026-12-17 an agent created another worktree while Zaprega’s primary
checkout matched the merge of [#58](https://github.com/zoltanmaric/zaprega/pull/58).
Only a registered worktree and local Obsidian settings appeared as untracked.
The owner asked to reuse clean checkouts of finished PRs and protect later
commits as well as uncommitted work. The PR head `421e199` and squash commit
`f733b5b` have identical trees but different histories. A branch name alone
cannot distinguish the original tip from subsequent work.

## Kedro-Viz dataset previews

The owner requested the [Verify public dataset previews rule](../../.apm/skills/kedro/SKILL.md#verify-public-dataset-previews) after reporting that 9 of 24 dataset previews were empty in a forecast review and that another review checked only an input. Copper Sushi's public PR records a subsequent check of 46 previews across six selectors. The PR does not record the earlier count. [Copper Sushi validation](https://github.com/zoltanmaric/coppersushi/pull/393)

The owner chose [reproducible product previews](../knowledge/kedro/previews.md#reproducible-product-previews) as a shared design principle. The [Observatory exporter](https://github.com/zoltanmaric/coppersushi/blob/e3f3cf8309a38ef4fe02d24ff436cbb8b867ae84/forecasts/web/graphs.py) deliberately omits local previews. A successful graph render alone cannot verify the data a reader can inspect.

## Kedro workflow ownership and registration

On 2026-12-03, the owner requested a shared default after reviewing Czarphage’s workflow layout. Keep the executable graph with the component that owns the workflow, and use the explicit registry to show which factory builds each public workflow. A public name used only by the registry can stay there. This is a placement and traceability rule. [Kedro skill](../../.apm/skills/kedro/SKILL.md) · [Pipeline guide](../knowledge/kedro/pipelines.md#organising-public-pipelines)

## Remove dangling Docker images

The owner authorized [dangling Docker image cleanup](../../.apm/instructions/docker-cleanup.instructions.md#reclaim-local-docker-disk-space) after a local Czarphage preview build ran out of Docker disk space. Removing dangling images reclaimed 9.8 GB and the build succeeded on retry. The amount reclaimed reflects that local Docker engine at the time of the incident.

On 2026-12-28, both local worker image builds for [Czarphage #147](https://github.com/LyzorTx/czarphage/pull/147) ran out of Docker disk space. Dangling image cleanup reclaimed zero bytes. Docker reported 21.3 GB of reclaimable build cache. The owner authorized `docker builder prune --force` for unused local build cache. The reported cache size was an estimate. No build cache was cleared during that check.


## Naming datasets and collections

During a consumer review, two proposed names implied different units: one organism with a list of files, or one link between an organism and a file. Asking what one row represented resolved the choice. The owner requested this question in the [shared naming guidance](../../.apm/instructions/implementation-boundaries.instructions.md).

## Layout for Zaprega knowledge ingestions

On 2026-12-06, the owner requested that future Zaprega knowledge ingestions
follow the [topic folder layout](../wiki-memory.md#where-new-zaprega-knowledge-goes).
The request followed the move of the [medallion research](../guides/medallion/index.md)
into a guide modeled on [Kedro](../knowledge/kedro/index.md). This records an
explicit preference for new Zaprega topics. It provides no evidence that
existing pages need migration.

On 2026-12-17 the [first CatBoost guide](https://github.com/zoltanmaric/zaprega/tree/b94269b8e24ebcbb49374433a426b6ac4837b058/zaprega-wiki/knowledge/catboost)
put the explanations in the index and repeated 450 manual links in a second
file. The owner asked for independently useful concepts and explicit links
between them in the [wiki skill](../../.apm/skills/llm-wiki/SKILL.md#record)
and [knowledge instructions](../knowledge/AGENTS.md). This is a layout
preference. No comparison established an optimal number of files.

The owner chose to keep the [ingestion workflow](../../.apm/skills/llm-wiki/references/ingestion.md)
inside the wiki skill. It relies on the same recall, ownership and citation
rules. Routine recording can skip the full source review. In the CatBoost case the original page count
survived verification, yet a reader looking for the default behavior of
[feature selection](../knowledge/catboost/feature-selection.md) still needed
to reconcile conflicting passages with the Python implementation.

The [first marimo ingestion](https://github.com/zoltanmaric/zaprega/tree/488fcd9a95cc1352a1d62625a7699df3501a3a44/zaprega-wiki/knowledge/marimo) covered the manual but missed [individual cell selection](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/table.py#L566) and [delaying slider updates](https://github.com/marimo-team/marimo/blob/0.26.1/marimo/_plugins/ui/_impl/input.py#L389). A fresh agent built an analysis. The review focused on making the examples runnable and missed both capabilities. Like the [lost checkpoint cue](#descriptive-wiki-indexes), the omission matters before an agent knows the feature name. On 2026-12-21 the owner chose discovery of supported approaches and the guide’s recommendations as the test for tool ingestions.

During the [marimo revision](https://github.com/zoltanmaric/zaprega/blob/b8f9c0d6d81c773d5c8fa73b1e09dc0d241d14c9/zaprega-wiki/knowledge/marimo/index.md), a fresh agent starting at the vault index found supported choices for five tasks without feature names. They covered selecting measurements, deferring queries, linking a chart to a table, navigating one report and refreshing a snapshot. This checks those routes. The two reviews used different tasks and cannot establish a change in success rate.

### Choosing between built-in approaches

On 2026-12-21 the owner asked for explicit guidance on how and when to use a tool. In a wiki-only trial, fresh Terra and Luna agents started at the vault index with a forecasting workflow design question. The question mentioned tags and pipelines. It asked for a design, with a general instruction to cite pertinent sections. Only the follow-up explicitly asked whether Kedro had a section on this choice.

On the initial audit revision, Sol cited the grouping guide before the follow-up. Sol had no paired baseline run, so its success alone cannot establish the effect of the change. The owner requested the [ceiling effect check](../harness-engineering.md#check-for-a-ceiling-effect) after the lighter models exposed a gap.

Terra and Luna both understood overlapping tags on [the original wiki](https://github.com/zoltanmaric/zaprega/tree/85742ee4b474b6df8681b7cd14e64b86ab40cfbe/zaprega-wiki) and [the first audit](https://github.com/zoltanmaric/zaprega/tree/e8f2258bba743dd0de09c413dd5cf1cb6d2d1c2b/zaprega-wiki). Neither cited the [grouping guide](https://docs.kedro.org/en/1.8.0/deploy/nodes_grouping/) in either answer. With a comparison in the Kedro index, Terra cited it immediately and Luna missed it. With the same comparison on the pipeline page, Terra cited it immediately and Luna on follow-up.

With the [revised design section](../knowledge/kedro/pipelines.md#how-to-design-a-kedro-project) linked from both indexes, both first answers cited the guide and distinguished graph composition, overlapping selections and dataset layers. One run per model and version tests this route. It cannot isolate the effect of the links from the revised text or establish a general success rate.

A separate question named no grouping mechanism and requested no citations. Both agents composed shared scoring into a nightly fit and a standalone run on a saved model. When the requirement changed to inspecting overlapping sets without another run, both chose tags. Luna incorrectly ruled out namespace selection for execution. After the note distinguished visual inspection from running a selection and linked the namespace option, a fresh Luna replay distinguished inspection from execution but supplied an invalid wiki URL and did not discuss namespace selection. Asked separately how to run an expandable group with its descendants, Luna identified `--namespaces` and the need for loadable inputs. This prompted answer leaves spontaneous recall of namespace execution open.

## Discover before building

The owner requested a [shared discovery rule](../../.apm/instructions/implementation-boundaries.instructions.md) after two cases in Copper Sushi. Work on [the Forecast Observatory](https://github.com/zoltanmaric/coppersushi/pull/431) duplicated a price fetch already handled by a collector. A later preview used a temporary server before checking the [documented development command](https://github.com/zoltanmaric/coppersushi/blob/9f4d68215a65583414304abab39a72c081eb86b5/README.md#mapbox-token). The server already served local map assets against published data. Forecasts needed its own route. Both cases came from one repository.

## Descriptive wiki indexes

On 2026-12-15 the owner asked for concise entries that let an agent decide
whether to open each document, including when a page gains a secondary
subject. This is a preference for [index maintenance](../../.apm/skills/llm-wiki/SKILL.md#llm-wiki).
The [search trial](wiki-adoption-trials.md#qmd-versus-ripgrep) did not compare
entry lengths or keyword formats. The [index rewrite trial](wiki-adoption-trials.md#index-length-and-answer-quality)
compared whole indexes and established no optimal entry length.

In the first rewrites, the [forecast storage entry](https://github.com/zoltanmaric/coppersushi/blob/6b59789f1a48c122f51767303b9f553dadbf88be/coppersushi-wiki/index.md#price-forecasting)
lost the S3 cue and the [Kedro catalog entry](https://github.com/zoltanmaric/zaprega/blob/0662a788304e7ef6429a022e530b203f51bc8c3f/zaprega-wiki/knowledge/kedro/index.md#read-by-task)
omitted incremental checkpoints. One rewrite also missed a component wiki.
The owner requested preserving distinctive terms, distinguishing related
pages and checking all indexes in scope. [Paired rewrite](wiki-adoption-trials.md#distinguishing-related-pages)

On 2026-12-17 the [MLflow introduction](https://github.com/zoltanmaric/zaprega/blob/0b7023da26cb426b0937344a7509a71ee5627942/zaprega-wiki/knowledge/mlflow/index.md) began with checkpoints and aliases. [CatBoost](https://github.com/zoltanmaric/zaprega/blob/0b7023da26cb426b0937344a7509a71ee5627942/zaprega-wiki/knowledge/catboost/index.md) began with tree construction and rescoring. Both satisfied the request for a short synthesis while leaving newcomers to infer what the software was for. The owner asked for the [knowledge indexes](../knowledge/AGENTS.md) to introduce the subject and its purpose first.

## Reaping the work touched by a PR

The owner requested a visible PR question about cleanup in the affected operation and asked Reaper to look for obsolete backward compatibility. See [Reaper discovery](../../.apm/skills/reaper/SKILL.md#discover).

## PR ownership

On 2026-12-15 the owner had to ask whether a forecast preview principle applied across projects and whether individual wiki corrections should change the shared skill. [#51](https://github.com/zoltanmaric/zaprega/pull/51) proposed a common way to reproduce product previews while leaving example selection to each project. [#49](https://github.com/zoltanmaric/zaprega/pull/49) taught the wiki skill to preserve search terms across rewrites. [#53](https://github.com/zoltanmaric/zaprega/pull/53) illustrates shared code too. The viewer inherits the host theme and validates the selected graph.

## Waiting for pull request changes

On 2026-12-28 the owner asked for the [pull-request skill](../../.apm/skills/pull-request/SKILL.md#lifecycle-protocol) to follow the event hint from GitHub CLI 2.108.0. The CLI skips events before the stream connects and during disconnections. Its `gh event listen --help` explains that events can repeat and that the default listener exits after one event.

## Corrections and review context

On 2026-12-28 the owner chose to [diagnose corrections](../../.apm/instructions/user-questions.instructions.md) and make [tests](../../.apm/instructions/testing.instructions.md), [prose](../../.apm/instructions/writing.instructions.md) and [data conventions](../../.apm/instructions/implementation-boundaries.instructions.md) understandable without the original conversation. These are preferences. Their effect on review time has not been measured.

For example, consider three orders with promised and actual delivery days. One arrived two days early, one arrived four days late and one is still open. A test for mean absolute delivery error among completed orders can show the three rows, select the result by customer and assert both the count of two and the mean of `(2 + 4) / 2` days. The reader can see why the open order contributes nothing to either total.

## Python layout

On 2026-12-28 the owner asked to keep short [Python function signatures](../../.apm/instructions/writing.instructions.md) compact and put each parameter on its own line when a signature wraps. Each project sets its own line length.

The owner also adopted explicit keyword arguments, keyword-only parameters and vertical [Kedro node and configuration layout](../../.apm/instructions/pipelines.instructions.md) from Kpler. These are shared style preferences.

The owner selected an 88-character default for Python and requested both Ruff formatting and the E501 line-length check in CI. The formatter can leave long comments and strings intact.

## README working directory

On 2026-12-28 the owner asked for [README commands](../../.apm/instructions/writing.instructions.md) to start in the directory containing the README. A component guide had told readers already in the component directory to enter it again.

## Python static checks

On 2026-12-28 the owner asked to keep agent iteration fast and delegate full
Python checks to CI. The owner chose shared Ruff correctness rules, project
mypy targets and errors-only Pylint for every Metaflow flow. A manually
maintained list could miss new flows. The [CI actions](../../README.md#python-style)
keep project dependencies and exceptions under consumer control.

## Checklist sign-off before human review

On 2026-12-29 the owner reported repeated handoffs that left checklist
sign-off to the human after independent review. The owner directed the
lead to publish Goldfish’s acceptance and verify the checklist and CI
before [handing the PR to a human](../../.apm/skills/pull-request/SKILL.md#lifecycle-protocol).

## CI feedback time and test scope

On 2026-12-30 the owner asked to measure elapsed time until all relevant CI
results are available, before and after a workflow change. Run independent
checks in parallel when the time saved justifies the runner minutes and setup
cost. Avoid repeating unaffected checks. Remove redundant work and investigate
slow tests before adding infrastructure, caches or parallelism. Keep meaningful
coverage. [CI workflow instructions](../../.apm/instructions/ci-workflows.instructions.md)

The owner also asked to use the smallest representative fixtures, with real
examples when practical. Exercise pure decisions directly and use full data
volumes when the behavior under test depends on volume.
[Testing instructions](../../.apm/instructions/testing.instructions.md)

## Dataset handoffs

On 2026-12-30 the owner asked Zaprega to share [pipeline defaults](../../.apm/instructions/pipelines.instructions.md) across projects. Review which handoffs consumers need before choosing what to save. The owner chose Parquet for collections and JSON for documents, with exceptions for native formats and other consumer needs. The owner clarified that repeating identifiers and context can make a record easier to understand or process independently and avoid unnecessary joins. The owner also asked to distinguish small, readable values from large or opaque payloads that readers can reference.

The owner asked to preserve rich tool reports and use stock Kedro adapters where they fit. A tool can produce both structured data and an independently useful report. The format defaults allow both, even when Kedro-Viz cannot preview the report.

The first draft of [#80](https://github.com/zoltanmaric/zaprega/pull/80) changed the general pipeline instructions and left the Kedro skill unchanged. The owner asked for a review of the whole skill against the [Kedro guide](../knowledge/kedro/index.md). Keep the actions in the [skill](../../.apm/skills/kedro/SKILL.md) and link each decision to its explanation, examples and evidence in the guide.

The owner asked to share [Python data contracts](../../.apm/instructions/implementation-boundaries.instructions.md) across projects and repeat the boundary checks in the Kedro skill. Use Pandera for tables and Pydantic for structured values. Prefer pandas for new tables to support the owner's mypy workflow. Introduce Polars when measured gains on a critical path justify it. For [multiple node outputs](../knowledge/kedro/catalog.md#type-the-values-of-a-multi-output-node), the owner chose a bare `TypedDict` with independently typed values.

The owner also asked to require fields that determine meaning and report invalid inputs where they enter. Use [fixtures](../../.apm/instructions/testing.instructions.md) that match the input contract of the operation under test. Exercise conversions through production code so test setup cannot hide a broken conversion.

The owner asked that saving and loading a dataset preserve its logical type. A catalog adapter that silently turns one domain value into another hides work from the graph. External inputs can have typed references. A node should expose each result it produces. The owner also asked to inspect saved intermediate values independently of later nodes.

## Docstrings and domain names

On 2026-12-30 the owner asked to adopt Kpler’s naming and docstring rules.
In a graph preview, “Show where the recorded checks belong” left the reader
guessing what a row contained. “Link each order to its inspection report”
illustrates the level of detail a reader needs. The owner also flagged a
generic “list pairs” step that never said what was paired. Use domain names
in code and keep the first sentence useful when read on its own.

On 2026-12-30 the owner asked for plural table names that tell readers
what one row represents. A table of attempted deliveries can include failed
or skipped attempts. Calling the rows delivery outcomes makes that clear.
The owner also asked to keep the same domain name in the Kedro graph,
the node signature and the Pandera schema where practical.
