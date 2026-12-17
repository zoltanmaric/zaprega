# Zaprega wiki

## Harness engineering

- [Improving an agent harness](harness-engineering.md) — Trace a failure to the tool, instruction or feedback that shaped it. Choose a domain type at the call site, replay a change with controls and verify longer tasks.
- [Design and review handoffs](design-and-review-handoffs.md) — What should survive a prototype? Decide where to keep requirements, test a spec with a fresh reader, trace review claims to code and judge whether delegation earns its cost.
- [Sharing a harness across repositories](harness-distribution.md) — Why package Zaprega as a project dependency? Compare alternatives, follow a local improvement upstream and identify scripts and runtime assumptions that must travel with a skill.
- [Wiki memory across projects](wiki-memory.md) — Decide what to record, which vault and checkout own it, and how to cite shared evidence. Choose between recording one finding and ingesting a manual. Find the layout for new topics and ways to test recall.

[Knowledge log](log.md) — Find when a decision changed and follow the dated entry to the relevant guide, source or experiment across the wiki.

## Machine-learning operations

**Start here:** [Machine learning operations (MLOps)](knowledge/mlops/index.md) — How does a model reach users and stay reliable? Choose what to automate, trace a customer alert to a fit and verify rollback when the input units change.

- [MLflow](knowledge/mlflow/index.md) — A platform for tracking experiments, managing model versions and evaluating AI agents. Trace a score to its checkpoint and dataset, identify the deployed model and check which agent traces reached evaluation.
- [CatBoost](knowledge/catboost/index.md) — A library for predicting outcomes from tables with decision trees. Why can validation beat training loss? Trace category statistics, check time splits and feature selection, reproduce MultiQuantile scores and follow tree selection through to a deployed prediction.
- [Preparing and verifying an ML release](ml-releases.md) — Decide what to publish and what to compute per request. Trace a prediction to its inputs and distinguish fresh-process serving checks from data validation and predictive evaluation.

## Pipeline engineering

- [Medallion architecture](knowledge/medallion/index.md) — A pattern for organizing data by stage of processing. What can readers trust in bronze, silver and gold? Choose what to retain, retry or reuse, then follow a weekly delivery report through a correction.
- [Tracing results with Kedro 1.8.0](knowledge/kedro/index.md) — A Python framework for building and running data pipelines. Distinguish a reproducible product example from a specific run in Kedro-Viz. Trace a forecast or batch measurement to contributing records and check that local and published previews agree.

### Working with Kedro

- [Project configuration](knowledge/kedro/projects.md) — Decide when to adopt a project scaffold and how to tell which environment, configuration overrides and parameters a run used.
- [Pipeline design](knowledge/kedro/pipelines.md) — Name and register public workflows, share calculations and choose between importing one function and composing a graph.
- [Execution and recovery](knowledge/kedro/execution.md) — Select part of a graph, compare runners and see why a missing-output run can retain an old result. Compare [lazy partition loading and incremental checkpoints](knowledge/kedro/partitions.md) when files arrive late.
- [Datasets and validation](knowledge/kedro/catalog.md) — Resolve catalog entries, enforce Pandera contracts and identify DVC or Delta Lake versions. Check when [filtered files pass the checkpoint](knowledge/kedro/partitions.md#will-a-rejected-file-be-retried).
- [Development and extensions](knowledge/kedro/development.md) — Debug a failing input in a notebook, choose between adapters and hooks, and see which input revisions MLflow misses when tracking saves.
- [Deployment](knowledge/kedro/deployment.md) — Check what enters the configuration archive, validate storage between scheduled tasks and compare Docker image selection with Azure ML job definitions.
- [Python API](knowledge/kedro/api.md) — Inspect project snapshots, retrieve adapters or loaded values, and check session lifetimes. Includes discrepancies between the 1.8.0 documentation and observed behavior.

## Evidence

### Wiki recall and shared instructions

- [Wiki recall trials](sources/wiki-adoption-trials.md) — How did QMD and ripgrep compare on passage retrieval and token cost? [Longer indexes](sources/wiki-adoption-trials.md#index-length-and-answer-quality) changed first choices while final answers stayed correct with search. Earlier trials caught disconnected digests and unwanted writes.
- [Tracing rules to evidence](sources/rule-provenance.md) — Which incidents or owner decisions led to checkout safeguards, Kedro-Viz previews, Docker cleanup, workflow discovery, PR ownership, topic folders and [descriptive wiki indexes](sources/rule-provenance.md#descriptive-wiki-indexes)?
- [Copper Sushi’s Zaprega adoption](sources/copper-sushi-adoption.md) — See what happened after removing duplicate wiki instructions in three Codex trials, how CI checks updates and how far Claude discovery was verified.
- [Microsoft Agent Package Manager](sources/microsoft-apm.md) — Compare locked installs, frozen checks and updates. Find how APM compiles instructions, why patch export can miss generated content and what package governance controls.

### Design, review and delegation

- [Specs and document lifetimes](sources/spec-lifetimes.md) — Why retire a completed plan while keeping a design decision? Hirschfeld separates product requirements, architectural choices, implementation plans and executable contracts by lifetime.
- [Fresh-context design review](sources/goldfish-review.md) — Rensin’s Goldfish Protocol asks a new reader to explain and critique a proposal using only the document and its sources. Reviewer count and cost remain open.
- [Copper Sushi’s implementation handoff replay](sources/review-handoff.md) — Why did reviewers miss a diagram placing local work in AWS? Follow skill discovery, checks against code, gaps in coverage records and tests of when to split a PR.
- [Copper Sushi’s delegation pilot](sources/review-delegation.md) — Each approach won twice and one comparison tied. See where delegation took longer, missed a handoff and required independent checks on who actually ran.
- [Naming functions and domain types](sources/naming-functions-and-types.md) — How often do developers choose the same identifier? Compare naming experiments, typed workflow examples and Python conventions before choosing a verb and result type.

### Testing agent behavior

- [Demystifying evals for AI agents](sources/agent-evals.md) — Anthropic explains how to pair action and restraint cases, isolate trials, calibrate graders and use transcripts to identify faulty fixtures or overly strict checks.
- [τ-bench](sources/tau-bench.md) — A return can leave the correct database state while skipping required confirmation. See how transcripts expose that failure and repeated trials measure consistency.
- [SWE-agent](sources/swe-agent.md) — On SWE-bench Lite, removing the editor reduced resolution from 18% to 10.3%. Separate experiments tested lint feedback and how search results appeared.
- [Agent distraction from stale issue references](sources/agent-distraction.md) — How often did agents encounter ticket references and follow closed issues? The study’s 41% figure counts closed tickets among unprompted detours, a narrower population than all sessions.

### Feedback during implementation and operation

- [Repository knowledge and agent interfaces](sources/openai-harness-engineering.md) — How one OpenAI team replaced a large instruction file with indexed knowledge, exposed application behavior to agents and enforced architectural constraints through linters.
- [Effective harnesses for long-running agents](sources/long-running-agents.md) — What did later sessions need from the initializer? Anthropic’s demo shows how a Git baseline and feature list helped handoffs and why HTTP checks missed broken workflows.
- [Comparing API implementations on real traffic](sources/messages-migration.md) — During the Messages API migration to Rust, small reproductions helped diagnose discrepancies. Review caught a service lookup shortcut and shadow traffic checked deployed behavior.
- [Performance investigations from alert to recovery](sources/performance-factory.md) — Follow an alert through diagnosis, review and measurement after deployment. Historical replays can leak later answers through memory or lose original evidence when metrics expire.

### Data architecture and release checks

- [MLflow manual and review limits](knowledge/mlflow/sources.md) — Find the 357-page review scope, a batch prediction test and source checks that resolve conflicting guidance on workspace access and tag filters.
- [CatBoost manual and review limits](knowledge/catboost/sources.md) — Identifies the English edition, the scope of the 450-page review, the MultiQuantile runtime check and swapped navigation labels for uncertainty and ONNX-ML parameters.
- [Medallion architecture sources](knowledge/medallion/sources.md) — Compare Databricks’ layer recommendations, the CIDR Lakehouse paper’s account of duplicate storage and Google Cloud’s guidance on recording pipeline metadata.
- [Google Cloud MLOps and TensorFlow checks](knowledge/mlops/sources.md) — Compare automation levels and triggers. Find implementation checks for SavedModel signature selection, ML Metadata events, TensorFlow Data Validation skew and drift, and InfraValidator queries.

### Kedro documentation and integrations

- [Kedro 1.8.0 manual and review limits](knowledge/kedro/sources.md) — Find the nine pages outside the home navigation, including execution diagrams and Marimo. Check the evidence for batch replay, worker hooks and incremental loading.
- [Jaffle Shop column lineage demo](sources/jaffle-shop-lineage.md) — Expand the `rename_payments` node in the documented prototype to see how an Ibis query plan reveals column transformations inside a Kedro graph.
- [Kedro-OpenLineage README](sources/kedro-openlineage-readme.md) — How did the plugin send run events to Marquez over HTTP? The example comes from a repository archived in July 2026.
- [Kedro-Docker 0.7.0 release notes](sources/kedro-docker-release.md) — See how to select pipelines with `kedro docker build --pipelines` and check when the generated Dockerfile falls back from `uv.lock` to `requirements.txt`.
- [Kedro AzureML Pipeline package description](sources/kedro-azureml-pipeline-package.md) — See how named jobs in `azureml.yml` share compute and workspace settings across manual and scheduled runs and how nodes map to Azure ML steps.
