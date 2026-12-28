# Test a Dagster graph at the execution boundary you need

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Use the smallest execution that exercises the behavior

| What you need to verify | API or entry point |
| --- | --- |
| A compute function handles inputs | Call the function. For a decorated op, asset or check that uses context, use `build_op_context`, `build_asset_context` or `build_asset_check_context`. Open the context with `with` when its resources are context managers. |
| A graph connects the expected values | Use `JobDefinition.execute_in_process()` or `GraphDefinition.execute_in_process()`. Check the value from `output_for_node("outer.inner")`. This replaces the configured executor, and a job's default filesystem I/O manager switches to memory. |
| An asset emits the correct data and events | Use `materialize_to_memory` to test without persistent artifact storage. Use `materialize` with the intended I/O manager to exercise writes. Provide upstream definitions alongside the selected asset so Dagster can resolve its inputs. |
| Workers load the code and exchange persisted outputs | Use `execute_job` with a persistent instance and an importable job passed through `reconstructable`. To inspect saved outputs, open the returned result as a context manager so its resources can load the values. |
| A deployed run enters the queue and can recover through the UI | Launch through the web UI, API or `dagster job launch`. Verify history and recovery against that same instance. |

[Execution APIs](https://dagster.io/docs/api/dagster/execution), [Run launchers](https://dagster.io/docs/deployment/execution/run-launchers), [Run recovery](deploy-run-workers.md)

Use `instance_for_test()` when the test requires a persistent instance without using your development history. It can temporarily set `DAGSTER_HOME` and remove its temporary directory when the context closes. A job produced by `graph.to_job()` can cross process boundaries by wrapping the call in a module-level function and passing that function to `reconstructable`. The basic reconstruction helper cannot reload notebook-local functions, closures or lambdas. [Test instance](https://dagster.io/docs/api/dagster/execution#dagster.instance_for_test), [Reconstructable jobs](https://dagster.io/docs/api/dagster/execution#reconstructable-jobs)

## Read the evidence produced by one run

Use the result's `run_id` and `all_events` to verify which steps ran, skipped, retried or materialized an asset. For failures, decide whether you want a thrown exception or a result with events. `execute_in_process` raises by default. `execute_job` defaults to returning a result. For a programmatic retry from failure, use `ReexecutionOptions.from_failure(run_id=..., instance=...)` with `execute_job`. This needs saved parent outputs that the new worker can load. [Execution results and re-execution](https://dagster.io/docs/api/dagster/execution), [Run retries](https://dagster.io/docs/deployment/execution/run-retries)

Attach evidence to the event that represents it. Use `context.add_asset_metadata` for materializations and pass a particular asset key for one output of a multi-asset. On partitioned assets, specify a partition key when a value belongs to one partition. Omitting it attaches metadata to all partitions materialized in that execution. For op output metadata, use `add_output_metadata` with the output name and the mapping key when needed. [Execution contexts](https://dagster.io/docs/api/dagster/execution#contexts)

## Diagnose a stopped or incomplete run

- Check `DagsterInvalidConfigError` against `validate_run_config(job_def, run_config)`. Inspect the resolved config using the actual job definition and op aliases used for the run.
- For `DagsterUserCodeExecutionError`, inspect the original exception. Dagster wraps exceptions from compute, resource initialization and other user functions to attach execution details.
- For a missing step output during re-execution, check the parent's output record and whether the active worker can read the original I/O location. A run record can survive in the instance database after a worker's local artifact storage disappears.

[Run config validation](https://dagster.io/docs/api/dagster/execution#dagster.validate_run_config), [Error classes](https://dagster.io/docs/api/dagster/errors), [Run recovery](deploy-run-workers.md)

## Read the realized branches of a dynamic job

For a [dynamic map and collect](build-work-units.md#does-each-item-need-a-visible-step-inside-the-current-run), inspect runtime step identifiers such as `process_file[march_reports]`. The mapping key is the part in brackets. Read the actual resolved steps as well as the graph template when comparing runs. In a step-dependent result, a key built from the item's identity helps correlate events. [Dynamic mapping and collect](https://dagster.io/docs/api/dagster/dynamic), [Local dynamic graph trial](trial.md)

## Retrieve a stored asset and its recorded history

Use `defs.get_asset_value_loader()` as a context manager when you need several values and want to reuse initialized resources. It invokes `IOManager.load_input` using the asset key, optional partition or partition range, and optional input definition metadata. Use `DagsterInstance.fetch_materializations` and `fetch_observations` for historical events. They return event records and a cursor for paging. Join a selected event's run ID to a run record when you need the originating run. [AssetValueLoader](https://dagster.io/docs/api/dagster/assets#dagster.AssetValueLoader), [Definitions](https://dagster.io/docs/api/dagster/definitions#dagster.Definitions.get_asset_value_loader), [Instance API](https://dagster.io/docs/api/dagster/internals#dagster.DagsterInstance)

The default filesystem manager stores op outputs under a run-specific path, and assets under paths based on their keys. A later asset materialization can replace the earlier value at the same path. For a retrospective audit, a historical event proves which run reported the materialization. Use an I/O manager or artifact location that retains the historical value if you also need to load that value. [Filesystem I/O manager](https://dagster.io/docs/api/dagster/io-managers#dagster.FilesystemIOManager)

To locate the right output in a custom I/O manager, distinguish `get_identifier()` for step values from `get_asset_identifier()` for an asset key and its partition. In `load_input`, `definition_metadata` applies to the consuming input. Read `upstream_output.definition_metadata` for its producer's definition metadata. For a partitioned dependency, use the asset partition fields for the mapped source partitions. `partition_key` alone describes the current run. [Input and output contexts](https://dagster.io/docs/api/dagster/io-managers#input-and-output-contexts)
