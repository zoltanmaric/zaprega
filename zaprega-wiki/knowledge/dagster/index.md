# How to use Dagster

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

Dagster is a Python orchestrator for data pipelines. Use it to describe
the data a workflow produces, schedule its work and inspect what happened
during a run. This guide separates the open source tools (OSS) from
Dagster+, the hosted service.

Start with the [worked example](walkthrough.md). Follow five numbers through
a filter and a calculation. Review the graph before you run it, then use the
event log to distinguish an empty result from a missing preview.

**An asset names a result. An op names work.** A job selects what to execute.
A run records one execution. A materialization records an asset update.
A single step can update several assets, and several steps can produce one
asset. Start with the view that answers your question.

| I want to… | Start here | Check next |
| --- | --- | --- |
| Challenge an input, branch or join | [Trace the graph](build-review.md) | [See the same fork in the asset and job views](trial.md) |
| Check which rows a sample represents | [Follow a sample to its run](walkthrough.md) | [Identify the stored value and partition](build-storage.md) |
| Process a day, replay a month or fan out per item | [Choose the unit of work](build-work-units.md) | [Choose a trigger](build-automation.md) |
| Flag bad data or prevent publication | [Test outputs and select checks](build-test.md) | [Compare four failures and see which one stopped the report](verification.md) |
| Recover only the failed work | [Find the failure](build-operate.md) | [Choose a recovery strategy and verify worker access](deploy-run-workers.md) |
| Compare a proposed change with production | [Review definitions locally](build-model.md) | [Compare asset definitions on Dagster+](deploy-branches.md) |

## Build and inspect a project

- [Start a project](build-model.md) and [generate definitions with components](build-components.md).
  Use the [CLI guide](api-cli.md) to check which project and interpreter loaded.
- [Inspect the effective definitions](api-definitions.md) when selections or dependencies surprise you.
  [Choose an execution API](api-execution.md) to exercise either the computation or the worker boundary.
- [Read run events and report external work](api-remote.md) using the Python, GraphQL and REST interfaces.

## Connect a tool

Choose [what Dagster should own](build-integrate-tools.md) or look up a provider
in the [directory of library integrations](connect-directory.md).

- **Acquire data.** [Observe Airflow or sync with Airbyte](connect-airbyte-airflow.md).
  [Choose a loader and decide who schedules it](connect-data-ingestion.md).
- **Transform and publish.** [Read and write tables](connect-tabular-storage.md),
  [run dbt](connect-dbt.md) and [trace a table into a dashboard](connect-lineage-and-reports.md).
- **Run other programs.** [Use Pipes for external processes](connect-external-compute.md),
  [choose an AWS service](connect-aws-services.md), [connect Databricks](connect-databricks.md)
  or [select a worker and integrate notebooks](connect-runtime-integrations.md).

## Operate or move a deployment

- [Host the open source services](deploy-oss.md) or [compare Dagster+ Serverless and Hybrid](deploy-hosted.md).
  Check [access, logs, credentials and usage credits](deploy-access-operations.md) before sharing samples.
- [Move an existing workflow](migration.md). Separately check [what happens to stored data, run history and automation](move-history.md).
- [Check compatibility and upgrade](releases.md). Consult the [source coverage and limitations](sources.md)
  for the edition, gaps and evidence behind these guides.

For a comparison with Kedro-Viz and Metaflow, see
[Could Dagster own both plans?](../../investigations/kedro-metaflow-integration.md#could-dagster-own-both-plans).
