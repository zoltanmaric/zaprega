# Knowledge log

## 2026-11-30 · Harness engineering

Ingested the [engineering method](harness-engineering.md), [design and review handoffs](design-and-review-handoffs.md), [distribution decision](harness-distribution.md) and [wiki memory trials](wiki-memory.md), with source digests in the [catalog](index.md#literature).

## 2026-11-30 · Machine-learning operations

Added [ML release guidance](guides/mlops/release.md) on portable artifacts, lineage, data checks and the limits of a serving trial.

## 2026-11-30 · Pull-request workflow

Recorded the shared [readiness policy and ownership of PR procedures](harness-distribution.md#what-to-extract-together).

## 2026-12-01 · Pull-request workflow

Recorded the [forecast cleanup behind the chisel decision](design-and-review-handoffs.md#decide-what-survives-exploration).

## 2026-12-01 · Pipeline engineering

Added [Kedro 1.8.0](knowledge/kedro/index.md) and its [source inventory](knowledge/kedro/sources.md). The guide traces a forecast and a batch measurement across graph definitions, stored versions and record keys, and identifies the run evidence each step needs.

The [Kedro skill](../.apm/skills/kedro/SKILL.md) makes the guide discoverable during system design and pipeline work. This is an explicitly chosen default. In two fresh Codex sessions, both system-design questions opened the guide. The forecast handoff answer used it to trace training and inference. The concurrent document rename answer stayed on HTTP semantics.

## 2026-12-02 · Pipeline engineering

Added a fresh-process check of every public dataset preview to the [Kedro skill](../.apm/skills/kedro/SKILL.md#verify-public-dataset-previews). [Rule provenance](sources/rule-provenance.md#kedro-viz-dataset-previews)

Documented [one folder per public Kedro workflow](knowledge/kedro/pipelines.md#organising-public-pipelines), how discovery finds its factory, and when to share a function or compose a graph.

In the [forecast rebuild](https://github.com/zoltanmaric/coppersushi/pull/400), the Viz stages `evaluate_forecasts` and `forecast_delivery_days` had factories called `scoring_pipeline` and `forecast_pipeline`. The [Kedro guide](knowledge/kedro/pipelines.md) now distinguishes single-purpose stage names, discovery factories and shared operations whose names remain visible within each caller.

## 2026-12-02 · Naming pipeline steps

Added [signature review guidance](knowledge/kedro/pipelines.md#naming-a-public-step) with two forecast renames and [sources on naming](guides/naming-functions-and-types.md).

## 2026-12-03 · Wiki ownership and Kedro plugins

A Copper Sushi plugin survey copied Kedro catalog validation and save-time MLflow logging into the project wiki even though both were already recorded here. The [wiki skill](../.apm/skills/llm-wiki/SKILL.md#record) now assigns ownership before writing each finding. Added the reusable examples to [Kedro deployment](knowledge/kedro/deployment.md#deployment-plugins) and [lineage inspection](knowledge/kedro/previews.md#inspecting-a-value-in-kedro-viz).

## 2026-12-03 · Kedro workflow placement

Recorded the shared default for [placing and registering workflow graphs](knowledge/kedro/pipelines.md#organising-public-pipelines). [Rule provenance](sources/rule-provenance.md#kedro-workflow-ownership-and-registration)

## 2026-12-06 · Pipeline engineering

Added [medallion layer promises and intermediate retention guidance](guides/medallion/index.md), with source notes on Databricks, the CIDR Lakehouse paper and Google Cloud MLOps metadata.

Expanded the guide into pages on layer promises, persistence and execution, with a worked delivery-report example.

## 2026-12-06 · Wiki layout

Recorded the owner's [layout for new Zaprega knowledge topics](wiki-memory.md#where-new-zaprega-knowledge-goes)
and linked it from the canonical wiki skill.

## 2026-12-14 · Discover before building

Recorded the [two Copper Sushi cases](sources/rule-provenance.md#discover-before-building) behind the shared implementation guidance.

## 2026-12-15 · Wiki recall

Recorded [why wiki recall still starts with the index and ripgrep](wiki-memory.md#finding-the-passage) after comparing ten answers with QMD.

The [wiki skill](../.apm/skills/llm-wiki/SKILL.md#llm-wiki) now covers
[descriptive entries](wiki-memory.md#what-an-index-entry-tells-a-reader)
at creation, after material edits and during maintenance.

Recorded [how index length affected recall and token use](sources/wiki-adoption-trials.md#index-length-and-answer-quality) and [what to check before shortening entries](wiki-memory.md#what-an-index-entry-tells-a-reader).

Recorded the [paired index rewrite](sources/wiki-adoption-trials.md#distinguishing-related-pages) behind the [maintenance guidance](sources/rule-provenance.md#descriptive-wiki-indexes).

## 2026-12-15 · PR ownership

Recorded the [ownership cases](sources/rule-provenance.md#pr-ownership) behind the first [review question](../.apm/skills/pull-request/references/pull_request_template.md#1-fission-and-ownership).

## 2026-12-15 · Kedro previews

Distinguished [reproducible product examples](knowledge/kedro/previews.md#reproducible-product-previews) from inspection of a specific run in the shared guide and Kedro skill.

## 2026-12-17 · CatBoost and linked concepts

The [CatBoost guide](knowledge/catboost/index.md) connects [category statistics](knowledge/catboost/categorical-features.md) to [validation leakage](knowledge/catboost/validation.md) and [quantile loss](knowledge/catboost/quantiles.md) to [interval coverage](knowledge/catboost/uncertainty.md). The [wiki layout](wiki-memory.md#where-new-zaprega-knowledge-goes) gives independently useful questions their own linked explanations.

## 2026-12-17 · Revisiting a manual

The wiki skill loads its [ingestion guide](wiki-memory.md#where-new-zaprega-knowledge-goes) on request to check both source coverage and retrieval. For CatBoost, the [feature selection default](knowledge/catboost/feature-selection.md) differs from the displayed call, and [total uncertainty](knowledge/catboost/uncertainty.md) has different output columns across objectives.

## 2026-12-17 · MultiQuantile aggregation

The [reported metric](knowledge/catboost/quantiles.md) in CatBoost 1.2.10 averages over quantile levels. The manual’s formula sums over them.

## 2026-12-17 · MLflow

The [MLflow guide](knowledge/mlflow/index.md) follows a score to its checkpoint and a request to its deployed version. The [source checks](knowledge/mlflow/sources.md) explain how a changed table can retain its digest, duplicate request IDs can still pair and old experiment files can change the default backend.

## 2026-12-17 · MLflow manual review

The [complete indexed text](knowledge/mlflow/sources.md) exposed conflicting guidance on workspace permissions and model tag filters. The [serving example](knowledge/mlflow/ml-serving.md) shows how a batch can lose rows. [Trace coverage](knowledge/mlflow/trace-coverage.md) explains why automatic scoring can miss long requests even at 100%.

## 2026-12-17 · Introducing knowledge topics

The [catalog](index.md#machine-learning-operations) and all four knowledge folders now introduce each subject and its purpose before the technical questions. [Why the opening matters](sources/rule-provenance.md#descriptive-wiki-indexes)

## 2026-12-17 · MLflow file storage

The [3.18.2 store test](knowledge/mlflow/sources.md#storage-selection-and-startup) separates URI selection from successful startup. The legacy opt-in also lets a file registry persist numbered versions.

The [registry lookup](knowledge/mlflow/sources.md#registry-destination) also showed that the default registry can differ from the tracking URI for a Databricks profile.

## 2026-12-17 · Reusing a checkout after a PR

A [clean checkout of finished work](wiki-memory.md#where-to-look-and-write) can host the next task. Check the local commit against the upstream branch or completed PR before switching branches.

## 2026-12-17 · Tracing Kedro results and reruns

The [Kedro guide](knowledge/kedro/index.md) separates a [record trace](knowledge/kedro/tracing.md) from [preview evidence](knowledge/kedro/previews.md). In a [checkpoint test](knowledge/kedro/partitions.md#a-late-file-below-the-checkpoint), a late file below the confirmed ID stayed unread even when a fresh loader returned an empty batch.

A [second test](knowledge/kedro/partitions.md#will-a-rejected-file-be-retried) showed that filtering out an invalid file still allowed confirmation of the whole batch. Raising an error left both files available for retry.

## 2026-12-17 · Reading Kedro-Viz previews

The [expanded preview count](knowledge/kedro/previews.md#what-does-previewing-first-96-rows-mean) measures the supplied sample. A captioned HTML table and the native grid use separate renderers.

## 2026-12-17 · Machine learning operations

The [MLOps guide](guides/mlops/index.md) follows a delivery alert from training through rollout and recovery. [Signature selection](knowledge/tensorflow-savedmodel/index.md) and [serving tests](knowledge/tfx-infravalidator/index.md) distinguish automatic signature selection from an explicit serving contract and a successful query from a correct decision. The [release example](guides/mlops/release.md#what-did-validation-establish) shows how a passing tolerance can still change an alert.

## 2026-12-17 · Source readings and engineering guides

[Google Cloud](knowledge/google-cloud-mlops/index.md) distinguishes releasing a workflow from running it. [Data validation](knowledge/tensorflow-data-validation/index.md) and [execution events](knowledge/ml-metadata/index.md) help separate bad inputs from affected fits. A [SavedModel signature](knowledge/tensorflow-savedmodel/signatures.md) can work in a client yet fail [InfraValidator’s request builder](knowledge/tfx-infravalidator/requests.md) before serving starts.

The [MLOps](guides/mlops/index.md) and [Medallion](guides/medallion/index.md) guides combine sources. [Individual documents, source collections and guides](wiki-memory.md#where-new-zaprega-knowledge-goes) now have separate routes from the catalog.

## 2026-12-17 · SavedModel verification

A [literal list](knowledge/tensorflow-savedmodel/sources.md#cli-inputs) passes the input parser used by TensorFlow 2.16.1. A NumPy constructor fails before the command can test the exported signature. A [standard export fingerprint](knowledge/tensorflow-savedmodel/sources.md#fingerprint) can stay unchanged when the vocabulary file changes.

## 2026-12-21 · Reviewing tool manuals

The [ingestion review](wiki-memory.md#where-new-zaprega-knowledge-goes) now checks whether an agent can discover a built-in solution from a task and identify when the guide recommends another approach.

## 2026-12-21 · Exploratory data analysis in MLOps

The [parcel example](guides/mlops/data.md#what-can-a-scan-tell-us-at-prediction-time) follows a delayed scan from exploration to a feature, a cutoff check and a predictive comparison. [Google Cloud’s Level 1](knowledge/google-cloud-mlops/levels.md#level-1) explains which calculations to share across experiments and production.

## 2026-12-21 · marimo notebooks

The [marimo manual](knowledge/marimo/index.md) connects [exploratory analysis](knowledge/marimo/exploration.md) to native table selection, linked charts and controls for expensive queries. [Replay checks](knowledge/marimo/sources.md) show why clearing a chart selection can return every row and how a valid query can lose its dependency on a frame.

## 2026-12-21 · Finding built-in features from a task

The [MLOps guide](guides/mlops/index.md) connects exploration to reusable calculations. The [Kedro](knowledge/kedro/execution.md), [MLflow](knowledge/mlflow/ml-tracking.md) and [CatBoost](knowledge/catboost/scoring.md) notes cover restart suggestions, trial capture and saved-model comparisons. [TensorFlow Data Validation](knowledge/tensorflow-data-validation/schema.md) can sample failing rows. [ML Metadata](knowledge/ml-metadata/lineage.md) can trace their dataset downstream. The [APM guide](guides/microsoft-apm.md) distinguishes local drift from an upstream update.

## 2026-12-21 · Choosing between built-in approaches

The [ingestion review](wiki-memory.md#where-new-zaprega-knowledge-goes) now checks whether a first design answer applies the author’s recommendations. [Kedro trials](sources/rule-provenance.md#choosing-between-built-in-approaches) tested where agents found the comparison. The same review covered [trial and model identity](knowledge/mlflow/ml-tracking.md#what-should-identify-a-result), [validation splits](knowledge/catboost/validation.md#how-should-i-split-the-data), [data checks](knowledge/tensorflow-data-validation/schema.md#which-check-should-i-use), [automation](guides/mlops/automation.md#how-much-automation-is-useful) and [instruction ownership](guides/microsoft-apm.md#how-should-shared-instructions-reach-a-project).

## 2026-12-21 · Ceiling effects in harness evaluations

The [harness guide](harness-engineering.md#check-for-a-ceiling-effect) explains when to rerun both versions with a lighter model. The [Kedro trials](sources/rule-provenance.md#choosing-between-built-in-approaches) distinguish knowing a feature from finding the guidance for choosing it.

## 2026-12-28 · Waiting for pull request changes

Recorded [why the pull-request skill starts listening before checking GitHub](sources/rule-provenance.md#waiting-for-pull-request-changes).

## 2026-12-28 · Reviewing work without the original conversation

Recorded the [owner’s review preferences](sources/rule-provenance.md#corrections-and-review-context) and a [fresh catalog check](knowledge/kedro/previews.md#check-saved-previews-in-ci) for saved previews.

## 2026-12-28 · Python layout

Recorded the owner’s [Python layout preferences](sources/rule-provenance.md#python-layout).

## 2026-12-28 · README working directory

Recorded [where readers start README commands](sources/rule-provenance.md#readme-working-directory) to avoid redundant directory changes.

## 2026-12-28 · Metaflow workflows

Added the [Metaflow guide](knowledge/metaflow/index.md) and [manual coverage](knowledge/metaflow/sources.md). A local run showed why resuming from the first step still uses the original file input and parameter.

## 2026-12-28 · Logical plans and physical execution plans

Recorded a [provisional split between pipeline design, orchestration and experiment tracking](investigations/kedro-metaflow-integration.md). Linked the [Kedro dataset and Viz checks](knowledge/kedro/sources.md#distributed-execution-checks), [Metaflow recovery and packaging trial](knowledge/metaflow/sources.md#kedro-integration-trial) and [MLflow comparison guidance](knowledge/mlflow/ml-tracking.md#which-run-should-i-compare).

## 2026-12-28 · Dagster

Added the [Dagster guide](knowledge/dagster/index.md) and [manual coverage](knowledge/dagster/sources.md).
[Local checks](knowledge/dagster/trial.md) traced one result across two graph views,
distinguished an empty event from a newer sample and recovered failed work.

## 2026-12-28 · Comparing Dagster with Kedro and Metaflow

The [integration investigation](investigations/kedro-metaflow-integration.md#should-we-switch-to-dagster)
weighs a shared definition and integrated recovery against switching graph
views and taking responsibility for Batch placement. The
[Dagster trial](knowledge/dagster/trial.md) records the local evidence.

## 2026-12-28 · Dagster decision

The [decision](investigations/kedro-metaflow-integration.md#should-we-switch-to-dagster)
keeps Kedro and Metaflow for visual review and native Batch placement.
It explains the historical preview risk and what would justify a switch.

## 2026-12-28 · Python static checks

Recorded [why agents use focused local checks and CI checks all flows](sources/rule-provenance.md#python-static-checks).

## 2026-12-28 · Local Docker build cache cleanup

Recorded the owner's [permission to prune unused build cache](sources/rule-provenance.md#remove-dangling-docker-images) when a local Docker task needs disk space.

## 2026-12-29 · Checklist sign-off

Recorded [who posts the checklist before human review](sources/rule-provenance.md#checklist-sign-off-before-human-review).

## 2026-12-30 · CI feedback time and test scope

Recorded the owner's [CI timing and test coverage guidance](sources/rule-provenance.md#ci-feedback-time-and-test-scope).

## 2026-12-30 · Dataset handoffs

Recorded the owner’s [defaults for simplifying handoffs, choosing stock adapters and preserving rich reports](sources/rule-provenance.md#dataset-handoffs). Recorded how to [type and validate multiple outputs](knowledge/kedro/catalog.md#type-the-values-of-a-multi-output-node). Reviewed the [Kedro skill](../.apm/skills/kedro/SKILL.md) against the [Kedro guide](knowledge/kedro/index.md).

## 2026-12-30 · Docstrings and domain names

Recorded the [owner’s naming and docstring guidance](sources/rule-provenance.md#docstrings-and-domain-names) and aligned the [Kedro registry example](knowledge/kedro/pipelines.md#organising-public-pipelines).

## 2026-12-30 · Dataset round trips

Recorded the [owner’s handoff rule](sources/rule-provenance.md#dataset-handoffs) and updated the [Kedro skill](../.apm/skills/kedro/SKILL.md) to check types on fresh reads and inspect saved intermediate results directly.

## 2026-12-30 · Name tables for their rows

Recorded the [owner’s naming preference](sources/rule-provenance.md#docstrings-and-domain-names) for tables and their corresponding Kedro inputs and Pandera schemas.
