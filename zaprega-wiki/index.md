# Zaprega wiki

## Harness engineering

- [Improving an agent harness](harness-engineering.md) — Trace a failure to the tool, instruction or feedback that shaped it. Check for ceiling effects with a lighter model, replay changes with controls, choose domain types and verify longer tasks.
- [Design and review handoffs](design-and-review-handoffs.md) — What should survive a prototype? Decide where to keep requirements, test a spec with a fresh reader, trace review claims to code and judge whether delegation earns its cost.
- [Sharing a harness across repositories](harness-distribution.md) — Why package Zaprega as a project dependency? Compare alternatives, follow a local improvement upstream and identify scripts and runtime assumptions that must travel with a skill.
- [Wiki memory across projects](wiki-memory.md) — Decide what to record, which vault and checkout own it, and how to cite shared evidence. Choose between recording one finding and ingesting a manual. Test whether an agent can discover built-in features and apply the author’s design guidance.

[Knowledge log](log.md) — Find when a decision changed and follow the dated entry to the relevant guide, source or experiment across the wiki.

## Investigations

- [Kedro and Metaflow integration for local and AWS Batch execution](investigations/kedro-metaflow-integration.md) — Compare Kedro’s logical plan with Metaflow’s physical execution plan. See [why we would keep both tools over Dagster](investigations/kedro-metaflow-integration.md#should-we-switch-to-dagster), how to recover a run and when to add MLflow tracking.

## Guides

These guides combine several sources to answer an engineering question. For one author's framework or a tool's behaviour, start with the [source collections](#knowledge).

- [Machine learning operations](guides/mlops/index.md) — Use exploratory data analysis (EDA) to inspect records behind a chart and test feature availability at prediction time. Choose between prediction, retraining and a code release. Trace an alert and verify rollback.
- [Preparing and verifying an ML release](guides/mlops/release.md) — Decide what to publish and what to compute per request. Trace a prediction to its inputs and distinguish fresh-process serving checks from data validation and predictive evaluation.
- [Medallion architecture](guides/medallion/index.md) — A pattern for organizing data by stage of processing. What can readers trust in bronze, silver and gold? Choose what to retain, retry or reuse, then follow a weekly delivery report through a correction.
- [Microsoft Agent Package Manager](guides/microsoft-apm.md) — Trace a deployed file or indirect dependency, choose generated or handwritten instructions and verify the compiled result. Distinguish locked installs, upstream updates and local drift. Check patch export limits and package governance.
- [Naming functions and domain types](guides/naming-functions-and-types.md) — How often do developers choose the same identifier? Compare naming experiments, typed workflow examples and Python conventions before choosing a verb and result type.

## Knowledge

### Machine learning operations

- [Google Cloud MLOps](knowledge/google-cloud-mlops/index.md) — Use levels 0–2 to identify manual handoffs. Distinguish a training trigger from promotion and find services for orchestration, historical feature retrieval and traffic splitting. [Article coverage](knowledge/google-cloud-mlops/sources.md)
- [TensorFlow Data Validation](knowledge/tensorflow-data-validation/index.md) — Profile data, sample failing rows and decide when a missing label is valid. Find a failing slice hidden by a passing total and compare training with serving or yesterday. [Article and checks](knowledge/tensorflow-data-validation/sources.md)
- [ML Metadata](knowledge/ml-metadata/index.md) — Record an execution and its inputs and outputs atomically. Trace a suspect dataset into dependent models and distinguish experiment membership, declared inputs and reported use. [Article and checks](knowledge/ml-metadata/sources.md)
- [TensorFlow SavedModel](knowledge/tensorflow-savedmodel/index.md) — Choose how to save a model for further training or inference. Inspect the exported signatures when Python succeeds and a serving client fails. [Article and checks](knowledge/tensorflow-savedmodel/sources.md)
- [TFX InfraValidator](knowledge/tfx-infravalidator/index.md) — Test a model across server versions before publishing it. Distinguish loading from answering a request, check deadlines and retries, and locate the warmup copy. [Article and checks](knowledge/tfx-infravalidator/sources.md)

### Tools and manuals

- [Dagster](knowledge/dagster/index.md) — Trace a result through assets and operations. Choose when validation should block publication, recover failed steps and compare open source with Dagster+. [Manual coverage and local checks](knowledge/dagster/sources.md)
- [Metaflow](knowledge/metaflow/index.md) — Run selected tasks on AWS Batch, join parallel results, recover a failed run and trace its artifacts. Choose when to move orchestration off the laptop, schedule a deployment or wait for upstream data. [Manual coverage and checks](knowledge/metaflow/sources.md)

- [marimo](knowledge/marimo/index.md) — A reactive Python notebook for exploratory data analysis (EDA). Profile and edit tables, link charts to records, query large inputs, test feature availability, control reruns, pair with an agent and publish interactive apps.
- [MLflow](knowledge/mlflow/index.md) — Track experiments automatically, compare tuning trials and measure resource use. Trace a score to its checkpoint and dataset, identify the deployed model and check which agent traces reached evaluation.
- [CatBoost](knowledge/catboost/index.md) — Train decision trees on tables. Handle categories directly, constrain predictions, check time splits and feature selection, reproduce MultiQuantile scores, resume training and compare saved models. Why can validation beat training loss?
- [Tracing results with Kedro 1.8.0](knowledge/kedro/index.md) — A Python framework for building and running data pipelines. Distinguish a reproducible product example from a specific run in Kedro-Viz. Trace a forecast or batch measurement to contributing records. Check saved previews in CI with a fresh catalog and compare local and published previews.

### Working with Kedro

- [Project configuration](knowledge/kedro/projects.md) — Decide when to adopt a project scaffold and how to tell which environment, configuration overrides and parameters a run used.
- [Pipeline design](knowledge/kedro/pipelines.md#how-to-design-a-kedro-project) — Choose pipelines, tags, namespaces or Viz layers. Decide which workflows to register, which handoffs to persist and how to reuse a graph with different settings.
- [Execution and recovery](knowledge/kedro/execution.md) — Resume a failed run from saved inputs, compare runners and see why a missing-output run can retain an old result. Compare [lazy partition loading and incremental checkpoints](knowledge/kedro/partitions.md) when files arrive late.
- [Datasets and validation](knowledge/kedro/catalog.md) — Avoid repetitive catalog entries with dataset factories, enforce Pandera contracts and identify DVC or Delta Lake versions. Check when [filtered files pass the checkpoint](knowledge/kedro/partitions.md#will-a-rejected-file-be-retried).
- [Development and extensions](knowledge/kedro/development.md) — Debug a failing input in a notebook, choose between adapters and hooks, and see which input revisions MLflow misses when tracking saves.
- [Deployment](knowledge/kedro/deployment.md) — Check what enters the configuration archive, validate storage between scheduled tasks and compare Docker image selection with Azure ML job definitions.
- [Python API](knowledge/kedro/api.md) — Inspect project snapshots, retrieve adapters or loaded values, and check session lifetimes. Includes discrepancies between the 1.8.0 documentation and observed behavior.

### Manual coverage

- [marimo 0.26.1 manual and checks](knowledge/marimo/sources.md) — Compare the navigation with the source tree. See when DuckDB loses a dependency, why a slider override fails and which tests pytest collects.
- [MLflow manual and review limits](knowledge/mlflow/sources.md) — Find the 357-page review scope, a batch prediction test and source checks that resolve conflicting guidance on workspace access and tag filters.
- [CatBoost manual and review limits](knowledge/catboost/sources.md) — Identifies the English edition, the scope of the 450-page review, the MultiQuantile runtime check and swapped navigation labels for uncertainty and ONNX-ML parameters.
- [Kedro 1.8.0 manual and review limits](knowledge/kedro/sources.md) — Find the nine pages outside the home navigation, including execution diagrams and Marimo. Check the evidence for batch replay, worker hooks and incremental loading.

## Literature

### Data architecture

- [Databricks Medallion guide](literature/databricks-medallion-guide.md) — What processing does Databricks recommend at each layer? See which guarantees depend on the underlying storage.
- [CIDR Lakehouse paper](literature/cidr-2021-lakehouse-paper.md) — Why does copying data to a warehouse introduce delays? Follow the argument for transactional metadata over shared files.
- [Medallion architecture sources](guides/medallion/sources.md) — Compare Databricks’ layer recommendations, the CIDR Lakehouse paper’s account of duplicate storage and Google Cloud’s guidance on recording pipeline metadata.

### Design and review

- [Specs and document lifetimes](literature/spec-lifetimes.md) — Why retire a completed plan while keeping a design decision? Hirschfeld separates product requirements, architectural choices, implementation plans and executable contracts by lifetime.
- [Fresh-context design review](literature/goldfish-review.md) — Rensin’s Goldfish Protocol asks a new reader to explain and critique a proposal using only the document and its sources. Reviewer count and cost remain open.

### Testing agent behavior

- [Demystifying evals for AI agents](literature/agent-evals.md) — Anthropic explains how to pair action and restraint cases, isolate trials, calibrate graders and use transcripts to identify faulty fixtures or overly strict checks.
- [τ-bench](literature/tau-bench.md) — A return can leave the correct database state while skipping required confirmation. See how transcripts expose that failure and repeated trials measure consistency.
- [SWE-agent](literature/swe-agent.md) — On SWE-bench Lite, removing the editor reduced resolution from 18% to 10.3%. Separate experiments tested lint feedback and how search results appeared.
- [Agent distraction from stale issue references](literature/agent-distraction.md) — How often did agents encounter ticket references and follow closed issues? The study’s 41% figure counts closed tickets among unprompted detours, a narrower population than all sessions.

### Feedback during implementation and operation

- [Repository knowledge and agent interfaces](literature/openai-harness-engineering.md) — How one OpenAI team replaced a large instruction file with indexed knowledge, exposed application behavior to agents and enforced architectural constraints through linters.
- [Effective harnesses for long-running agents](literature/long-running-agents.md) — What did later sessions need from the initializer? Anthropic’s demo shows how a Git baseline and feature list helped handoffs and why HTTP checks missed broken workflows.
- [Comparing API implementations on real traffic](literature/messages-migration.md) — During the Messages API migration to Rust, small reproductions helped diagnose discrepancies. Review caught a service lookup shortcut and shadow traffic checked deployed behavior.
- [Performance investigations from alert to recovery](literature/performance-factory.md) — Follow an alert through diagnosis, review and measurement after deployment. Historical replays can leak later answers through memory or lose original evidence when metrics expire.

### Kedro integrations

- [Jaffle Shop column lineage demo](literature/jaffle-shop-lineage.md) — Expand the `rename_payments` node in the documented prototype to see how an Ibis query plan reveals column transformations inside a Kedro graph.
- [Kedro-OpenLineage README](literature/kedro-openlineage-readme.md) — How did the plugin send run events to Marquez over HTTP? The example comes from a repository archived in July 2026.
- [Kedro-Docker 0.7.0 release notes](literature/kedro-docker-release.md) — See how to select pipelines with `kedro docker build --pipelines` and check when the generated Dockerfile falls back from `uv.lock` to `requirements.txt`.
- [Kedro AzureML Pipeline package description](literature/kedro-azureml-pipeline-package.md) — See how named jobs in `azureml.yml` share compute and workspace settings across manual and scheduled runs and how nodes map to Azure ML steps.

## Internal evidence

- [Wiki recall trials](sources/wiki-adoption-trials.md) — How did QMD and ripgrep compare on passage retrieval and token cost? [Longer indexes](sources/wiki-adoption-trials.md#index-length-and-answer-quality) changed first choices while final answers stayed correct with search. Earlier trials caught disconnected digests and unwanted writes.
- [Tracing rules to evidence](sources/rule-provenance.md) — Which incidents or owner decisions led to [dataset handoff defaults](sources/rule-provenance.md#dataset-handoffs), checkout safeguards, Kedro-Viz previews, Docker cleanup, workflow discovery, PR ownership, [checklist sign-off](sources/rule-provenance.md#checklist-sign-off-before-human-review), [event notifications](sources/rule-provenance.md#waiting-for-pull-request-changes), topic folders and [descriptive wiki indexes](sources/rule-provenance.md#descriptive-wiki-indexes)? See also [README working directories](sources/rule-provenance.md#readme-working-directory), [Python layout](sources/rule-provenance.md#python-layout), [Python static checks](sources/rule-provenance.md#python-static-checks), [CI feedback time and test scope](sources/rule-provenance.md#ci-feedback-time-and-test-scope) and [review preferences for corrections, tests, prose and data conventions](sources/rule-provenance.md#corrections-and-review-context).
- [Copper Sushi’s Zaprega adoption](sources/copper-sushi-adoption.md) — See what happened after removing duplicate wiki instructions in three Codex trials, how CI checks updates and how far Claude discovery was verified.
- [Copper Sushi’s implementation handoff replay](sources/review-handoff.md) — Why did reviewers miss a diagram placing local work in AWS? Follow skill discovery, checks against code, gaps in coverage records and tests of when to split a PR.
- [Copper Sushi’s delegation pilot](sources/review-delegation.md) — Each approach won twice and one comparison tied. See where delegation took longer, missed a handoff and required independent checks on who actually ran.
