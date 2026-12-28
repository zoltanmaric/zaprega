# Test definitions and verify data quality

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## What should each test exercise?

Use a direct Python call to test a transform, pass small values for
upstream arguments, and substitute external clients with test resources.
Build a context with `build_asset_context(partition_key=...)` when the
asset uses partition information. When wiring matters, materialize a
small selection in a test instance and confirm the events and values.
For a multi-asset with external inputs, supply matching asset specs and
a test I/O manager that returns the fixture for each key. Use a test of
the real deployment path when worker isolation or external I/O is the
behavior under review. `execute_in_process` uses an in-process executor.
[Testing assets and ops](https://dagster.io/docs/guides/test/unit-testing-assets-and-ops)
· [Execution APIs for each test boundary](api-execution.md)

For partitioned jobs, test key generation and the mapped run config with
`validate_run_config`. Execute one partition to test the wiring. Use
`dg check defs` to check imports and definitions, then inspect the
dependency set and run output when a factory or component adds edges.
[Testing partitioned configuration](https://dagster.io/docs/guides/test/testing-partitioned-config-and-jobs)
· [Testing component definitions](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/testing-component-definitions)

## When should validation be an asset check?

Use `@asset_check` for a named condition about resulting data, such as a
required column or a valid range. Attach measured values and the reason
for a failure to `AssetCheckResult`. Look for the result on the Checks tab
and in the producing run. By default, an asset job runs its associated
checks and downstream materialization can continue after a failed check.
Set `blocking=True` and use error severity for a failed check that must
block downstream steps. Check that the selected job actually includes the
check and that a separate downstream trigger uses the right gate.
[Local test of all four cases](verification.md) · [Asset checks](https://dagster.io/docs/guides/test/asset-checks)
· [Blocking checks in automation](https://dagster.io/docs/guides/automate/declarative-automation/customizing-automation-conditions/customizing-eager-condition#waiting-for-all-blocking-asset-checks-to-complete-before-executing)

Use a separately scheduled check when testing stored output without
recomputing it. Use a multi-asset check for several checks that share a
read, or inline check specs for values available only during computation.
Inline checks share that compute step. When enabling subsetting, respect
`selected_asset_check_keys`. Partitioned checks are preview and must
use the same partition definition as the asset.
[Scheduling checks](https://dagster.io/docs/guides/test/asset-checks#scheduling-and-monitoring-asset-checks)
· [Subsetting checks](https://dagster.io/docs/guides/test/running-a-subset-of-asset-checks)

A schema change check compares consecutive materializations. A data
contract check compares the actual schema with a versioned expectation.
The manual shows a YAML contract implemented by user code, with missing,
extra and type-mismatched columns in the result. Check the same run and
partition as the data under review if another run can materialize it
concurrently. Test a check against both a matching output and a
representative violation.
[Table metadata and schema change checks](https://dagster.io/docs/guides/build/assets/metadata-and-tags/table-metadata#ensuring-table-schema-consistency)
· [Data contracts](https://dagster.io/docs/guides/test/data-contracts)
