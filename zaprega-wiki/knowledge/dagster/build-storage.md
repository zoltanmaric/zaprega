# Choose how assets read and write data

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Should the asset use an I/O manager or a resource?

Use an I/O manager when functions accept values and return values that
share a storage convention. Dagster passes an upstream value into the
downstream function and calls the manager to persist the result. For
example, `DuckDBPandasIOManager` stores DataFrames in DuckDB.
`FilesystemIOManager` writes pickle files locally, and `S3PickleIOManager`
uses object storage. Pick a manager whose type support and storage
conventions match the actual data.
[I/O managers and built-in options](https://dagster.io/docs/guides/build/io-managers)

Use a resource and explicit `deps` when SQL writes tables directly, a
tool already handles I/O, or the data is too large to load into Python.
The dependency declares the lineage and execution order. The asset is
responsible for using the intended tables or files and for writing them
safely. For a handoff across code locations, Dagster renders lineage but
the assets execute in separate runs. If the downstream needs an input
value, include an upstream `AssetSpec(...).with_io_manager_key(...)` in
its location and bind the manager there.
[Passing data between assets](https://dagster.io/docs/guides/build/assets/passing-data-between-assets)
· [Dependencies across code locations](https://dagster.io/docs/guides/build/assets/defining-assets-with-asset-dependencies#defining-asset-dependencies-across-code-locations)

## How do I set the connection or change it by environment?

Bind a `ConfigurableResource` in `Definitions.resources` and inject it by
name. Use `ResourceParam[T]` for an existing Python client without Dagster
configuration. Use `EnvVar` for runtime resolution of resource credentials
and `configure_at_launch()` when a sensor or operator must choose resource
settings per run. A nested resource that also needs launch-time settings
needs its own top-level key. Keep initialization and cleanup in
`setup_for_execution` and `teardown_after_execution`, or use
`yield_for_execution` for a context manager. A multiprocess run initializes
resources in separate processes, so an in-memory cache or connection
does not provide persistence across steps.
[Configuring resources](https://dagster.io/docs/guides/build/external-resources/configuring-resources)
· [Bare Python objects](https://dagster.io/docs/guides/build/external-resources/using-bare-python-objects-as-resources)
· [Resource lifecycle](https://dagster.io/docs/guides/build/external-resources/managing-resource-state)

## When do I need to write an I/O manager?

Only extend storage behavior if the maintained manager cannot satisfy
the handoff. Implement `handle_output` and `load_input` using the same
path, key or table rule. Use a per-input manager if one consumer needs
a different representation. At output time, read the output definition's
metadata from `context.definition_metadata`. At input time, use
`context.upstream_output.definition_metadata` for the upstream spec.
Event metadata from a materialization is stored separately and does not
automatically travel through this input context.
[Custom I/O manager](https://dagster.io/docs/guides/build/io-managers/defining-a-custom-io-manager)

Give partitioned outputs distinct, reproducible storage scopes. For
example, when daily output uses all hourly inputs, load the mapped
hourly partition keys. The default filesystem manager can return a
dictionary of partition values for a multi-partition input. Check how a
manager distinguishes missing inputs from present but empty outputs.
A local path can work in one process or on a shared filesystem. Workers
on separate hosts must be able to access the same durable data for
downstream execution and re-execution.
[Handling partitioned inputs](https://dagster.io/docs/guides/build/io-managers/defining-a-custom-io-manager#handling-partitioned-assets)
· [Partition dependencies](https://dagster.io/docs/guides/build/partitions-and-backfills/defining-dependencies-between-partitioned-assets)
