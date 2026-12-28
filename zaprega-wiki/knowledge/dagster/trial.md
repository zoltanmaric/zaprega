# What can a reviewer see in Dagster?

Status: local observations · Review: unreviewed · Dagster OSS 1.13.35 · Updated: 2026-12-28

The local trial used Python 3.13, the matching webserver, a persistent
instance directory and the default filesystem I/O manager. Two synthetic
jobs tested graph review and failure recovery. A separate in-process
test combined mapped work with the five tables. See also the
[smaller runnable example](walkthrough.md).

## Can a reviewer trace a fork before execution?

The first job used one [graph-backed asset](https://dagster.io/docs/guides/build/assets/graph-backed-assets)
per operation to give the operation and dataset distinct names.
In Lineage, `positive_numbers` fed `doubles`, `triples` and `totals`.
The two calculated tables also fed `totals`. The direct edge made it
possible to ask why the join still needed the original numbers.

In Jobs, turn off **View as Asset Graph** and enable **Explode graphs**.
At fit-to-screen zoom some labels were truncated. Selecting the addition
op showed all three input names. Its description explained that the
original numbers supplied the lookup keys. **Yielded Assets** linked
to `totals`. Both views used the executable definitions. Neither view
alternated operations with dataset nodes.

## Which rows belonged to which run?

The prototype attached a full count, column schema and up to five records
with `MetadataValue.table` as [runtime metadata](https://dagster.io/docs/guides/build/assets/metadata-and-tags).
We inspected each sample and count in the catalog and in Lineage. After
**Materialize all**, all five sidebar links identified the same run.

| Asset | All rows, in column order |
| --- | --- |
| submitted_numbers | −1, 0, 2, 3, 4 |
| positive_numbers | 2, 3, 4 |
| doubles | (2, 4), (3, 6), (4, 8) |
| triples | (2, 6), (3, 9), (4, 12) |
| totals | (2, 10), (3, 15), (4, 20) |

Four successful runs tested what survives a later write.

1. With sample metadata, the first run recorded three totals.
2. With the same inputs and no custom metadata, the totals event showed
   only the storage path.
3. With inputs −1 and 0, the totals event showed zero and column headers
   with no rows.
4. Restoring the first input produced three totals again.

After the fourth run, following the third run's materialization to
Overview showed a historical banner but linked to the fourth run and
displayed its three rows, even after reload. The third run's log and
selected **Events** record still showed zero. All four runs used the
same unpartitioned totals path. For this release and route, check
the event and its run ID. [Historical metadata and stored values](api-execution.md#retrieve-a-stored-asset-and-its-recorded-history)
can have different lifetimes.

## Can one graph record table updates and retry individual items?

A separate test kept the five asset keys and changed the work inside
`doubles`. An op emitted one `DynamicOutput` per positive number, using
the number as its mapping key. A mapped op doubled each number with
one retry allowed. A third op collected the rows and attached the sample
and count. The other branch and the three-input join stayed unchanged.
See [dynamic mapping](build-work-units.md#does-each-item-need-a-visible-step-inside-the-current-run).

| Synthetic input | Resolved steps | Recorded tables |
| --- | --- | --- |
| −1, 0, 2, 3, 4 | The first attempt for 4 failed by design. Only `doubles.double_one[4]` retried. Keys 2 and 3 succeeded once each. | Five updates. The joined rows were (2, 10), (3, 15) and (4, 20). |
| −1, 0 | No mapped step ran. Collection and the join still ran. | Five updates. The input had two rows and all four downstream tables had zero. |

Both runs used `dagster.materialize` in process. For all ten events the
recorded count and sample matched the entire small output. This test
inspected events and values in temporary instances. It did not exercise
the browser, remote workers or recovery in a child run.

## What ran again after a failure?

A separate [dynamic job](https://dagster.io/docs/api/dagster/dynamic)
mapped a calculation over 2, 3 and 4 and collected its outputs. The job
graph showed one mapped operation before launch. The run listed the keys.

- When 4 failed once, a step retry succeeded in the same run.
- When 4 exhausted its retry after `dagster job execute`, the UI action
  **From failure** returned HTTP 500. The run lacked `remote_job_origin`.
  The installed GraphQL handler required that field in
  [launch_execution.py](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/dagster-graphql/dagster_graphql/implementation/execution/launch_execution.py#L91).
- Launchpad and `dagster job launch` recorded the origin. After 4 failed
  twice, **From failure** created a child run in each case. The test
  disabled the injected failure for child runs. Only item 4 and the join
  ran again. The join loaded all three results and returned 10, 15 and 20.

The browser logged Apollo client and scrolling warnings. Console errors
and server logs were inspected. A complete browser network trace was
unavailable. The child runs tested manual recovery. [Automatic run retries](deploy-run-workers.md)
require separate configuration.

## What did the AWS check establish?

We checked the [OSS run launchers](https://dagster.io/docs/deployment/execution/run-launchers),
[AWS deployment guide](https://dagster.io/docs/deployment/oss/deployment-options/aws)
and [dagster-aws 0.29.35](https://pypi.org/project/dagster-aws/0.29.35/),
including its Pipes client exports. ECS supports a task per run or per
step. We found no built-in AWS Batch launcher, executor or Pipes client
there. This check did not survey third-party integrations or run cloud
jobs. See [choosing an AWS integration](connect-aws-services.md).
