# Review the graph and trace a result

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

The documentation describes the UI. See the [local review trial](trial.md)
for observations from execution and browser inspection.

## Which boundaries should reviewers see?

An asset is a named data product. An op is a unit of computation. Make an
intermediate an asset when reviewers need to find its schema, materialization
history or checks independently, or when another consumer uses it. Keep
short work that always runs together in one asset. If several operations
produce one asset but each operation needs a separate retry boundary, use
`@graph_asset` to compose ops behind it. The asset graph exposes the output
asset. The ops remain part of the execution graph.
[Defining assets](https://dagster.io/docs/guides/build/assets/defining-assets)
· [Graph-backed assets](https://dagster.io/docs/guides/build/assets/graph-backed-assets)

If one operation produces several distinct tables, use `@multi_asset`
and give each table its own asset spec. The tables appear separately in
lineage but share a step. Storage transactions determine which writes can
survive a partial failure. For outputs from a graph of ops, use
`@graph_multi_asset`. If it supports selection by output, enable
`can_subset`, and design the ops that emit shared outputs to yield only the
selected ones. Check the actual materialization events for a one-output
selection before relying on it.
[Choosing ETL boundaries](https://dagster.io/docs/guides/build/assets/modeling-etl-pipelines)
· [Subsetting graph-backed assets](https://dagster.io/docs/guides/build/assets/graph-backed-assets#advanced-subsetting-graph-backed-assets)

In the open-source UI, start from Assets for global lineage, or open a
named job and its Overview to inspect the job graph. After a launch,
use the run's timing view and event log to see which steps actually ran.
The current definition and a previous run can describe different
revisions. Dagster+ records code-location history and changes in asset
keys, tags, dependencies, metadata, partition definitions and versions.
Its code-location rollback selects an earlier deployment image.
[UI reference](https://dagster.io/docs/guides/operate/webserver)
· [Dagster+ project history](https://dagster.io/docs/guides/build/projects/dagster-plus-project-history)

## How do I isolate the path under review?

- Enter `key:"ingest"+ and +key:"report"` in global asset lineage to
  focus on the path from an input to a particular output. A leading
  `+` selects upstream and a trailing `+` selects downstream. Add a
  number to limit the number of layers. `roots(...)` and `sinks(...)`
  apply to the selected subgraph.
- Use the same selection in `dg list defs --assets` to check the scope,
  or in `define_asset_job(selection=...)` for a named job. A launch
  can select only what should be computed. Decide which previously
  materialized dependencies the run will read.
- Use a group for the primary visual hierarchy and tags for other ways
  to search. In 1.13.9 and later, slash-separated group names create
  expandable nested groups. Kind tags identify technologies.
- `changed_in_branch` is a Dagster+ branch deployment filter. It can
  select a reason such as new assets, dependency changes or code
  version changes. Column, table name and asset health status selection
  filters also require Dagster+.

[Asset selection syntax](https://dagster.io/docs/guides/build/assets/asset-selection-syntax/reference)
· [Selections for paths](https://dagster.io/docs/guides/build/assets/asset-selection-syntax/examples)
· [Nested groups](https://dagster.io/docs/guides/build/assets/metadata-and-tags/groups#nested-groups)

## What can a reviewer see after materialization?

Give the definition a description, owner and expected schema. At
materialization, record the observed schema, total or partition row count
and a durable reference to the output, as appropriate. Standard keys
include `dagster/column_schema`, `dagster/row_count`,
`dagster/partition_row_count` and `dagster/uri`. Numeric runtime values
can appear as a time series. Use the materialization event for the run
and partition under review when the latest Overview could represent a
different run.
[Asset metadata](https://dagster.io/docs/guides/build/assets/metadata-and-tags)
· [Table metadata](https://dagster.io/docs/guides/build/assets/metadata-and-tags/table-metadata)

For a row preview, attach a small, approved sample as event metadata and
record its scope. The ETL tutorial queries the materialized partition and
attaches its preview as Markdown. Record a zero-row count when a successful
query returns no rows. Leave a separate indication when a preview could
not be read. A screenshot or a table schema alone cannot establish
which values a run produced.
[Runnable example with a table sample](walkthrough.md) · [Partitioned ETL preview example](https://dagster.io/docs/examples/full-pipelines/etl-pipeline/partition-asset)

For column dependencies, emit `TableColumnLineage` with
`dagster/column_lineage` or use an integration such as dbt that can supply
it. The interactive column-lineage view is Dagster+. Asset-level lineage
and declared schema are available for open-source review. Source code
references are beta. They can link a Python definition or its generator's
configuration to a file or Git URL.
[Column lineage](https://dagster.io/docs/guides/build/assets/metadata-and-tags/column-level-lineage)
· [Code references](https://dagster.io/docs/guides/build/assets/metadata-and-tags#source-code)

## What does an unsynced asset mean?

The versioning guide tracks code versions and the versions of inputs to
a materialization. A changed definition, dependency set or upstream data
version can mark an asset unsynced. That indication is local to the
asset. Editing upstream code can mark the upstream asset unsynced.
A new upstream materialization can then change the downstream status.
For an output whose content can change without changes in code or
declared inputs, supply a data version that reflects the result. Use
storage that retains the exact artifact when historical replay needs it.
[Asset versioning and caching](https://dagster.io/docs/guides/build/assets/asset-versioning-and-caching)

## How do I review conditional execution?

Use explicit named outputs to give a fixed set of alternative branches
a place in the graph. The branch op declares optional outputs and
yields only the chosen output. Ops that need an output that was never
emitted skip execution. Inspect the run event log to see the branch that
actually executed. When the input determines how many copies exist,
use [dynamic mapping](build-work-units.md#does-each-item-need-a-visible-step-inside-the-current-run)
and inspect the resolved step keys in the run.
[Op graph patterns](https://dagster.io/docs/guides/build/ops/graphs#with-conditional-branching)
· [Dynamic graphs](https://dagster.io/docs/guides/build/ops/dynamic-graphs)

Compose an op graph once and bind resources, configuration or executors
with `graph.to_job(...)` if environments need different settings.
Nested graphs can simplify the operation view. To run a subset of an
op job, use op selection in the Launchpad. This syntax differs from asset
selection. For example, `*step` selects the step and all ancestors. An unconnected
input may need configuration or an input manager. To reuse outputs from
one specific parent run, use re-execution and verify that those outputs
still exist in reachable storage.
[Op jobs](https://dagster.io/docs/guides/build/jobs/op-jobs)
· [Nested graphs](https://dagster.io/docs/guides/build/ops/nesting-graphs)
· [Job execution](https://dagster.io/docs/guides/build/jobs/job-execution)
· [Job inputs](https://dagster.io/docs/guides/build/jobs/unconnected-inputs)
