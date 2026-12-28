# Inspect the definitions a Dagster project exposes

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Load the same code as the webserver

Expose one `Definitions` collection at a Python entry point, or use `@dagster.definitions` to build it lazily when the code location loads. In a project managed by `dg`, `load_from_defs_folder` discovers Python definitions and YAML component instances and combines them. Run `dg check defs` against the loaded project. Inside a Python test, `Definitions.validate_loadable(defs)` checks for duplicate names or asset keys, unresolved jobs, missing resources and invalid partition mappings. [Definitions](https://dagster.io/docs/api/dagster/definitions), [Loading component definitions](https://dagster.io/docs/api/dagster/components#loading-component-definitions), [CLI](api-cli.md)

Use `Definitions.merge` to combine collections when you need explicit assembly. A merge rejects conflicting resources, loggers or executors. The resource bindings in `Definitions` apply to assets, while a job composed directly from ops can specify its job bindings at creation. Keep the code location boundary when comparing the loaded collection to the UI. [Definitions API](https://dagster.io/docs/api/dagster/definitions)

## Separate definition settings from run settings

For the choice between ordinary definitions and a component, and for manifest-backed loading, see [component design](build-components.md). A component's schema describes the configuration used to create the graph at load time. An op or asset's `Config` and the job's `RunConfig` describe one execution of that graph. Use [run configuration](build-model.md#how-do-i-give-an-operator-a-configuration-field) for operator inputs. [Components API](https://dagster.io/docs/api/dagster/components), [Configuration API](https://dagster.io/docs/api/dagster/config)

## Inspect named datasets and their checks

Use `resolve_all_asset_specs()` or `AssetsDefinition.asset_deps` to inspect the effective edges. Use `map_asset_specs` and `merge_attributes` for repeated spec updates. When inspecting existing repositories, use `get_job(name)` to load only one lazily defined job, while `get_all_jobs()` constructs every job. For new code, Dagster recommends `Definitions`. [Assets API](https://dagster.io/docs/api/dagster/assets), [Repository API](https://dagster.io/docs/api/dagster/repositories)

Use `define_asset_job` to make a named selection. `AssetSelection.assets(...)` also selects checks for those assets by default. To run only checks, use `checks_for_assets` or `checks`. For a multi-asset op that always produces multiple outputs, `required_multi_asset_neighbors()` expands the selection to include outputs necessary for that invocation. Selective outputs need `can_subset=True` and compute code that emits the appropriate results. For a graph that produces several assets, verify the dependencies for each output. The default `AssetsDefinition.from_graph` assumes each output depends on every input, and `internal_asset_deps` can refine the edges. [Assets and selections](https://dagster.io/docs/api/dagster/assets), [Asset checks](https://dagster.io/docs/api/dagster/asset-checks)

A failed `ERROR` result from a blocking check can stop downstream assets in the same run. A warning check records the result and leaves computation available. If a blocking check emits no result, Dagster can proceed downstream and log a warning. A multi-asset op must handle its own in-step dependencies when a blocking check fails. For schema drift, `build_column_schema_change_checks` compares consecutive materializations with `dagster/column_schema` metadata and is beta. Use a check against an explicit expected schema to enforce a fixed contract. Use `FreshnessPolicy` for timing expectations. The older freshness check builders are superseded. [Asset checks API](https://dagster.io/docs/api/dagster/asset-checks), [Freshness policies](https://dagster.io/docs/api/dagster/assets#freshness-policies)
