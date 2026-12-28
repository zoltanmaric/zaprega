# Choose the unit of work, history and recovery

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

Source scope: Dagster 1.13.35 stable documentation, including the examples
linked below. The performance and pricing comparisons in the examples
depend on workload and deployment.

## Does each item need durable state?

- Use a partition when each item has a stable key, its own materialization
  state, and a reason to run or backfill it independently. Daily time windows
  and customer IDs are examples. Use the same partition definition on related
  assets when they share the unit of work.
- Use typed run configuration when the value is a setting for an invocation.
  For example, a test limit can vary between runs without creating another
  asset partition.
- Combine them when history is per customer but the processing options can
  vary. A new configuration value alone does not establish a new partition
  history.
[Partitions versus run configuration](https://dagster.io/docs/examples/best-practices/partitions-vs-config)

## Does each item need a visible step inside the current run?

If the number of items is only known at run time, an op can emit
`DynamicOutput` values with distinct mapping keys. Use `.map()` in the
composition function to create a step for each value and `.collect()`
before an aggregate step. This works inside a graph-backed asset, so the
asset can represent the final product and the run can show the mapped
steps. Plan for independent retries and concurrent execution through the
executor you select. The mapped items are run steps. Use partitions when
they also need durable per-item asset state.
[Dynamic fan-out](https://dagster.io/docs/examples/best-practices/dynamic-fanout)
· [Dynamic outputs versus Python parallelism](https://dagster.io/docs/examples/best-practices/dynamic-vs-parallel)

For short operations where one failure boundary is sufficient, batch
inputs or parallelize within the step. That reduces orchestration overhead
and leaves item-level retry and progress reporting to your code. The docs
also show how to map each expensive group to a Dagster step and use
ordinary parallelism inside each group. Measure step launch overhead and
retry cost for the actual executor before choosing the group size.
[Dynamic outputs versus Python parallelism](https://dagster.io/docs/examples/best-practices/dynamic-vs-parallel#hybrid-approach)

## How many partitions should a backfill run cover?

| Workload | Backfill approach | What the asset needs to handle |
| --- | --- | --- |
| An unreliable API or expensive processing for each key | One run per partition, the default | One `context.partition_key` |
| Many fast, independent keys | `BackfillPolicy.multi_run(max_partitions_per_run=...)` | Loop over or batch-query `context.partition_keys` |
| One efficient query for a whole time range | `BackfillPolicy.single_run()` | Read `context.partition_time_window` and write the full range |

Larger batches reduce startup overhead and increase the amount of work that
a failed step can repeat. Ensure the compute function and storage layer
handle the full range. The source examples show set-based queries for work
a database can do in bulk, threads for waiting on I/O and process pools
for CPU work.
[Backfill strategies](https://dagster.io/docs/examples/best-practices/partition-backfill-strategies)

## How do partition references map across assets?

Dagster maps equal partition definitions by key and time windows by
overlap. For example, a daily summary can load every hourly partition
that intersects that day. Supply `AssetDep(asset=hourly, partition_mapping=...)` for a
lineage dependency or `AssetIn(partition_mapping=...)` to load a different
range. Use the existing mapping types, such as a time-window mapping
with both offsets set to `-1` for the previous window. Use a dynamic
partition definition when keys appear at runtime, and return a
`SensorResult` that adds keys and requests the corresponding runs.
If storage retention deletes partitions, use a separate synchronization
step for the dynamic keys. The storage and the catalog have independent
lifetimes.
[Partition dependencies](https://dagster.io/docs/guides/build/partitions-and-backfills/defining-dependencies-between-partitioned-assets)
· [Partitioning assets](https://dagster.io/docs/guides/build/partitions-and-backfills/partitioning-assets)
· [Retention and partition synchronization](https://dagster.io/docs/guides/build/partitions-and-backfills/data-retention)

For a yearly batch query or a many-key backfill, launch from the asset
surface and check the effective backfill policy. A single-run backfill
from an asset job depends on the selected assets sharing the same
policy. Review progress by partition and use the backfill details to
find the individual runs.
[Launching and observing backfills](https://dagster.io/docs/guides/build/partitions-and-backfills/backfilling-data)
