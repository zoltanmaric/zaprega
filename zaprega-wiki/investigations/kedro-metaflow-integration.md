# Kedro and Metaflow integration for local and AWS Batch execution

**Working decision · 28 December 2026 · Open to revision.** For a team that
reviews data pipelines visually and runs the same work locally and on AWS
Batch, keep the **logical plan in Kedro** and describe the **physical
execution plan in Metaflow**. Leave MLflow out until comparing experiments
becomes a recurring need. [Dagster](#could-dagster-own-both-plans)
can express both plans in one project. For this use case, reviewing an
operation beside its datasets and retaining native Batch placement carry
more weight than having one application for graph review and recovery.

This is a design under evaluation. It does not prescribe a stack for every
project. The terms describe the roles we want these tools to play. There is
no automatic query optimizer translating one plan into the other.

## What should a reviewer be able to challenge?

A reviewer should be able to open the graph before a run, point to an
operation and ask why it consumes a particular dataset. Changing that
dependency in the reviewed definition must change what the worker executes.
After a run, the reviewer should be able to identify the inputs behind a
particular result and distinguish an empty table from a missing preview.

| View | Question | Owner |
| --- | --- | --- |
| Logical plan | What produces each dataset? Which operations depend on it? | Registered Kedro nodes, datasets and parameters, visible in Kedro-Viz |
| Physical execution plan | Which nodes share a process? Which work repeats per item? Where can we retry independently? | Metaflow steps, transitions, placement and resource settings |
| Execution record | Which items ran, overlapped, failed, retried or reused a result? | Metaflow run, task and attempt records, linked to Batch jobs and logs |
| Result evidence | Which input versions, settings and outputs explain this row? | The application’s saved results and catalog, bound to the selected run |
| Experiment comparison | Which settings improved a metric on the same evaluation data? | MLflow Tracking if that question earns a separate service |

The distinction is practical. A logical fork says two calculations can
proceed independently. A schedule can put them in the same worker. Only the
task timings can establish whether separate workers actually overlapped.

## Follow one example through both plans

Suppose a report selects orders, calculates charges and discounts from the
same selection, then joins both results to the selected orders. In
Kedro-Viz the reviewer should see the selection feed both calculations
**and the final join**. The reviewer can ask whether an order with no
discount survives the join.

For a small report, one worker can run the entire graph. For a distributed
report, assume each order belongs to one partition and both calculations
depend only on that partition. A Metaflow step can invoke the registered
selection, then use [foreach and a join](../knowledge/metaflow/development.md)
to run the same Kedro subpipeline for each partition. Each worker can keep
the two calculations and their join together. The final step collects the
partition results. If a discount depends on totals across all orders, this
split changes the answer. That dependency belongs in the logical plan.

One logical operation can therefore have many task instances. One task can
also run several logical operations. Retain the selected pipeline and node
names, partition key and result reference with the task so a reviewer can
move between the views. A task duration alone cannot tell how long each
node inside it took.

The logical plan owns what counts as a valid empty result. For example, an
absent input can be an error while a valid input with no matches yields a
zero-row report. The execution plan can skip an empty fan-out and still
invoke the same publication logic. Keep the validation rule in one place.

## How much machinery does that require?

Use one explicit flow per distributed workflow. At each boundary, run the
selected registered Kedro nodes with their effective configuration. Keep a
boundary when a different machine, independent recovery or reuse justifies
saving the intermediate result. Start by keeping in-memory dependencies
together. [Check what another worker can actually reload](../knowledge/kedro/deployment.md#choose-and-validate-task-boundaries).

- **Full local run.** Exercise the same Metaflow transitions, partitioning
  and collection with local processes. This tests orchestration before a
  paid run. The local environment still needs the tools and access to any
  remote inputs. Local placement alone cannot make cloud storage optional.
- **Full AWS run.** Select Batch for the demanding steps and use the shared
  datastore. Lightweight coordination can stay local. Keep the data selection
  and calculations identical. Compare outputs on the same fixed input before
  claiming parity. Packaging, permissions and external writes need separate
  checks. See [placement](../knowledge/metaflow/scaling.md) and
  [worker environments](../knowledge/metaflow/environments.md).
- **Focused development.** Keep stock Kedro for breakpoints, a selected
  node, an input check or a genuinely single-process pipeline. A partial
  replay cannot establish full-run parity. Maintaining a second implementation
  of the complete workflow would add a second place to fix each change.

A short command for each environment is a usability goal. Kedro’s
[environment and runner options](../knowledge/kedro/deployment.md#who-selects-the-runner)
are separate. The experiment below tested an explicit connection between
them. The final entry point remains open. A single outer node that hides
all the reviewed operations would defeat the reason to use Kedro-Viz.

### How to follow a run without hosting another UI

At launch, report the exact Metaflow run path and where its metadata lives.
During execution, use terminal output and [task logs](../knowledge/metaflow/results.md).
For remote workers, follow the job ID to Batch and CloudWatch. Afterward,
open the saved outputs for that run in a fresh catalog. Bind previews to
those outputs. A sample derived from a final report may explain the result
without proving that the displayed intermediate was ever stored.

Save the association between the run, its input versions, settings, code
and worker image, task attempts and published results. A resumed run has
its own identity and can reference earlier tasks. A changed input calls for
a new run. An S3 path alone can point to different bytes tomorrow.

**Deferred** are a hosted Metaflow UI and metadata service, an adapter for
[Kedro-Viz Workflow](../knowledge/kedro/previews.md#inspecting-a-value-in-kedro-viz)
and MLflow. The initial tradeoff is that another laptop cannot discover
local metadata by reading S3 alone. The local coordinator must stay alive
even when all expensive work runs remotely. Shared visibility and unattended
execution are [different infrastructure decisions](../knowledge/metaflow/infrastructure.md).

## Why not generate the physical plan?

A pure converter can extract the dependency order without knowing what the
functions calculate. It cannot infer whether a list should be processed as
a whole, once per item or in groups. It also needs to know where values can
cross a process boundary, how to combine partition results and which writes
are safe to retry. Adding those decisions to configuration can amount to
designing another workflow language.

The strongest case for generation is preventing drift. Handwritten flows
can silently select the wrong nodes, duplicate a calculation or use default
settings in place of overrides. Check that the selected nodes run with the
same parameters and that a change to the registered dependency reaches both
placements. Keeping the same function names in two implementations is weak
evidence. If several flows repeat the same grouping and recovery rules,
revisit generation for those patterns first.

### What the experiments established

These were local checks with Python 3.13, Kedro 1.8.0 and Metaflow 2.19.41.
They test mechanisms. The proposed full architecture has not been tested on
Batch. See [Kedro checks](../knowledge/kedro/sources.md#distributed-execution-checks)
and [Metaflow checks](../knowledge/metaflow/sources.md#kedro-integration-trial).

| Question | Observation | Consequence |
| --- | --- | --- |
| Can a plain Kedro invocation start a flow? | A launch node called Metaflow Runner. Three workers each ran a registered arithmetic pipeline. Inputs 2, 3 and 4 returned 10, 15 and 20. | The integration is feasible. The outer graph only showed the launch call for that work. |
| Can the same flow select remote workers? | An environment override attached Batch to the worker alone. Offline validation required S3. | Configuration selected placement. Remote execution and equal results remain unverified. |
| Can a failed partition recover? | The worker for 4 failed. Resume reused two successful tasks and repeated only 4. | This is useful when redoing successful work is costly. It does not roll back external writes. |
| Does the code package start elsewhere? | A fresh directory exposed missing project metadata, then a missing local environment. Explicit packaged environments worked. | Test the worker from the shipped layout. |
| Can every dependency become a transition? | Two of five empty graph translations failed join checks. Removing redundant ordering edges let all five pass. | The original data edges still matter. Graph validation cannot test the handoff. |
| Can every group run separately? | The first check flagged one in-memory value. Resolving custom dataset classes exposed six more. | A saved preview and a reloadable worker input are different contracts. |

## Could Dagster own both plans?

For local execution, yes. Keeping AWS Batch requires additional integration
work. The [Dagster 1.13.35 trial](../knowledge/dagster/trial.md) kept the
selection, two calculations and a three-input join in one definition.
The direct dependency from selection to join remained visible. A second
test [mapped work inside one asset](../knowledge/dagster/trial.md#can-one-graph-record-table-updates-and-retry-individual-items).
Only the failed item retried. All five tables still recorded one update
each. When the selection was empty, the join produced an empty table.
This test ran in process. It verified the combination of table updates
and per-item retries. It did not establish parallel execution on workers.

**Before a run**, a reviewer can challenge the direct edge in asset
lineage. To see the operation and its three inputs, open the job, turn
off **View as Asset Graph** and enable **Explode graphs**. These views
share executable definitions. The author decides which intermediates
deserve [separate asset histories](../knowledge/dagster/build-review.md#which-boundaries-should-reviewers-see).
Kedro-Viz puts operations and datasets on the same canvas within one
pipeline. It also needs a second view when a launch node hides a worker
pipeline. [Dagster+ branch deployments](../knowledge/dagster/deploy-branches.md)
can highlight changes to asset definitions. An unchanged edge can still
carry different rows after a code change.

**After a run**, Dagster OSS keeps step attempts, logs and asset events
in one application. The trial supplied counts, schemas and sample rows.
The built-in sidebar rendered all five samples. After a later write,
[the empty run's historical Overview](../knowledge/dagster/trial.md#which-rows-belonged-to-which-run)
showed newer rows. Its selected event still showed zero. Check the event
against the producing run and retain [versioned outputs](../knowledge/dagster/api-execution.md#retrieve-a-stored-asset-and-its-recorded-history)
for replay. In [Dagster+ Hybrid](../knowledge/dagster/deploy-hosted.md#what-leaves-a-hybrid-environment),
preview metadata can reach the hosted service even when workers run locally.

**For recovery**, both Metaflow and Dagster reused successful items. In a
separate [Dagster job](../knowledge/dagster/trial.md#what-ran-again-after-a-failure),
the UI reran item 4 and the join after Launchpad or `dagster job launch`.
The same action failed after `dagster job execute`. The latter run lacked
the origin the UI needed. [Check the launch path](../knowledge/dagster/api-cli.md#does-dg-launch-test-the-configured-launcher)
before treating a local run as a deployment test.

**For AWS Batch**, the [AWS library check](../knowledge/dagster/trial.md#what-did-the-aws-check-establish)
found ECS placement and no Batch launcher, executor or Pipes client in
`dagster-aws` 0.29.35. A step could submit a Batch job through the AWS
SDK. The team would own tracking, cancellation and safe retries after
an uncertain submission. A [custom Pipes client](../knowledge/dagster/connect-external-compute.md#customize-only-the-part-that-differs)
could bring back events. Neither approach was tested on AWS.

## Which alternatives would change the decision?

| Option | What it buys | When to reconsider |
| --- | --- | --- |
| Native Kedro alone | A directly reviewable graph with minimal setup | All work fits one process and reruns are cheap. Start here for that case. |
| [Direct AWS Batch runner](../knowledge/kedro/deployment.md#who-selects-the-runner) | One graph and fewer frameworks for static jobs | Job dependencies and saved outputs suffice. The team can own packaging, tracking and recovery after a code fix. |
| Metaflow alone | One flow definition with artifacts and task inspection | Reviewers can reason from steps and task artifacts without a separate graph of named datasets. |
| [Airflow](../knowledge/kedro/deployment.md#what-do-deployment-integrations-generate) | A maintained Kedro DAG generator and strong scheduled backfills | Operating a scheduler is already justified by recurring date-based work. |
| [Prefect](../knowledge/kedro/deployment.md#what-do-deployment-integrations-generate) | Dynamic Python control flow and task mapping | That flexibility outweighs adapting the Kedro example and handling Batch job completion. |
| [AWS Step Functions](../knowledge/metaflow/production.md) | Coordination survives the launching machine | Unattended completion matters. The 2.19.41 integration rejects conditional transitions such as the trial’s empty branch. Deploying that flow would require a change. |
| [MLflow](../knowledge/mlflow/ml-tracking.md#which-run-should-i-compare) | Searchable metrics, parameters and artifacts across experiments | Repeated comparisons on identified datasets justify tracking the extra records. |
| [Dagster](#could-dagster-own-both-plans) | One project for lineage, step attempts and recovery | Reviewers can follow the linked views and verify historical inputs. Native Batch placement is optional or maintaining a Batch integration is worthwhile. |

The most useful next test is a small run that crosses one real worker
boundary. Change a parameter, exercise empty and failed inputs, and compare
the selected outputs after a fresh start and a resume. If maintaining the
mapping still requires a second implementation of the analytical graph,
reopen the decision.
