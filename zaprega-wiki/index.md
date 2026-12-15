# Zaprega wiki

## Harness engineering

- [Improving an agent harness](harness-engineering.md) — trace a task failure, change the harness, and replay it with a control.
- [Design and review handoffs](design-and-review-handoffs.md) — scope a spec, test it with a fresh reader, and evaluate review or delegation.
- [Sharing a harness across repositories](harness-distribution.md) — package choices, contribution workflow, dependency ownership and upgrades.
- [Wiki memory across projects](wiki-memory.md) — what to record, where to write it, how to judge index length and describe pages, cite shared evidence and test recall across vaults.

## Machine-learning operations

- [Preparing and verifying an ML release](ml-releases.md) — what to publish, how to trace a result, and what a release test establishes.

## Pipeline engineering

- [Medallion architecture](knowledge/medallion/index.md) — layer promises, retention decisions, and a worked example of publishing and reproducing a report.

- [Tracing results with Kedro 1.8.0](knowledge/kedro/index.md) — follow a forecast or batch measurement back to the records and artifacts that produced it.
- [Project configuration](knowledge/kedro/projects.md) · [Pipeline execution](knowledge/kedro/pipelines.md) · [Datasets and validation](knowledge/kedro/catalog.md) · [Development and extensions](knowledge/kedro/development.md) · [Deployment](knowledge/kedro/deployment.md) · [Python API](knowledge/kedro/api.md)

## Evidence

- [Medallion architecture sources](knowledge/medallion/sources.md) — Databricks, the CIDR Lakehouse paper and Google Cloud MLOps metadata.

- [Jaffle Shop column lineage demo](sources/jaffle-shop-lineage.md) — Ibis query plans inside a Kedro graph.
- [Kedro-OpenLineage README](sources/kedro-openlineage-readme.md) — Archived example of sending run events to Marquez.
- [Kedro-Docker 0.7.0 release notes](sources/kedro-docker-release.md) — Pipeline selection and dependency inputs.
- [Kedro AzureML Pipeline package description](sources/kedro-azureml-pipeline-package.md) — Named jobs and graph translation.

- [Naming functions and domain types](sources/naming-functions-and-types.md) — identifier selection, typed workflows and Python conventions.
- [Kedro 1.8.0 documentation inventory](knowledge/kedro/sources.md) — page-level source guide and scope.

- [TensorFlow guides to ML releases](sources/tensorflow-release-checks.md)

- [Agent distraction from stale issue references](sources/agent-distraction.md)
- [Demystifying evals for AI agents](sources/agent-evals.md)
- [Copper Sushi’s Zaprega adoption](sources/copper-sushi-adoption.md)
- [Fresh-context design review](sources/goldfish-review.md)
- [Effective harnesses for long-running agents](sources/long-running-agents.md)
- [Comparing API implementations on real traffic](sources/messages-migration.md)
- [Microsoft Agent Package Manager](sources/microsoft-apm.md)
- [Repository knowledge and agent interfaces](sources/openai-harness-engineering.md)
- [Performance investigations from alert to recovery](sources/performance-factory.md)
- [Copper Sushi’s delegation pilot](sources/review-delegation.md)
- [Copper Sushi’s implementation handoff replay](sources/review-handoff.md)
- [Tracing rules to evidence](sources/rule-provenance.md) — incidents and owner decisions behind shared rules, including descriptive wiki indexes and checking existing workflows before building tools.
- [Specs and document lifetimes](sources/spec-lifetimes.md)
- [SWE-agent](sources/swe-agent.md)
- [τ-bench](sources/tau-bench.md)
- [Wiki recall trials](sources/wiki-adoption-trials.md) — How did longer indexes affect page selection, answer quality and token use? Also compares QMD with ripgrep and checks for missing links and unwanted notes.

[Knowledge log](log.md)
