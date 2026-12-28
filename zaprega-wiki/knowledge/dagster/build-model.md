# Start a Dagster project and review its definitions

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## What should appear as an asset?

Use one asset for a named data product that consumers can identify, such as a
table, file or model. The decorated function describes how Dagster can produce
it. A dependency between assets describes lineage. Use an external asset
specification when another system produces the data, or when it represents
infrastructure such as a Kafka stream that Dagster does not materialize.
[Dagster basics tutorial](https://dagster.io/docs/dagster-basics-tutorial)
· [External stream example](https://dagster.io/docs/examples/best-practices/observing-streaming-processes#pattern-1-external-asset)

A function argument named for an upstream asset asks Dagster to load its
value. Use `deps` when the downstream code reads the upstream data itself,
such as a SQL statement that joins pre-existing tables. The order and
lineage are visible even when the data goes directly through the database.
[Asset dependencies tutorial](https://dagster.io/docs/dagster-basics-tutorial/dependencies)

## What should I inspect before the first run?

1. Scaffold a project with `create-dagster`. The tutorial uses `uvx` to invoke
   it and installs a separate environment for the project. Its generated
   `definitions.py` loads assets and other objects from the `defs` folder.
2. Run `dg check defs` in the project directory. This checks that the
   definitions load and the component YAML is valid.
3. Start `dg dev`. In the UI, reload definitions and inspect the asset
   catalog and lineage. Select a subset to review one branch, then
   materialize it with its required upstream data available. The tutorial
   also uses `dg launch --assets "*"` to launch a local run.
[Project setup](https://dagster.io/docs/dagster-basics-tutorial/projects)
· [Asset definitions and first run](https://dagster.io/docs/dagster-basics-tutorial/assets)

When several assets or checks need the same database or client, bind a
resource in `Definitions.resources` and inject it by name into the
functions. The tutorial uses a DuckDB resource. Inspect the resource's Uses
view in the deployment definitions to see which assets depend on it.
[Resources tutorial](https://dagster.io/docs/dagster-basics-tutorial/resources)

## When should I generate definitions?

Start with ordinary Python definitions. When the same operation produces
many named assets and differs mainly by settings, use a built-in component
or write a reusable component. Give it a typed configuration model and
return `Definitions` from `build_defs`. Scaffold a configured instance so its
`defs.yaml` names the component type and supplies the attributes. Remove
definitions for any keys the component now owns. Check loading and compare
the resulting lineage before running each generated asset. Bind each loop
item to its own function or factory call when generating compute functions.
[Custom component tutorial](https://dagster.io/docs/dagster-basics-tutorial/custom-components)

For a fixed processing time, a schedule couples cron timing with a target.
The tutorial scaffold returns a skip reason until the author supplies
a run request. For data arriving outside a fixed timetable, the external
stream example shows a sensor that checks for work and reports a clear
reason when it skips a tick.
[Schedules tutorial](https://dagster.io/docs/dagster-basics-tutorial/schedules)
· [Freshness trigger example](https://dagster.io/docs/examples/best-practices/observing-streaming-processes#pattern-4-freshness-trigger)

## When should I split the project or change its layout?

Keep a single project while its dependencies and ownership fit one
environment. Use a workspace with separate projects when teams need
separate dependency environments. The CLI starts each project's code
location in its own process. Asset lineage can span locations, and
different locations require different runs. `dg.toml` is the documented
starting point for a new OSS workspace. `workspace.yaml` remains
documented for loading modules, files and independently hosted gRPC
code servers.
[Creating workspaces](https://dagster.io/docs/guides/build/projects/workspaces/creating-workspaces)
· [Workspace YAML](https://dagster.io/docs/guides/build/projects/workspaces/workspace-yaml)

An existing project can merge definitions from one component with its
handwritten definitions using `build_defs_for_component` and
`Definitions.merge`. To adopt autoloading gradually, configure `dg`,
load the `defs` folder, and merge definitions still outside the folder.
Move each part once and use `dg list defs` to compare the visible graph.
The registry entry point for custom components takes effect when the
package is reinstalled.
[Adding a component to an existing project](https://dagster.io/docs/guides/build/projects/moving-to-components/adding-components-to-existing-project)
· [Making an existing project compatible with dg](https://dagster.io/docs/guides/build/projects/moving-to-components/migrating-project)

## How do I give an operator a configuration field?

Declare typed fields on a `Config` subclass and use it for the asset's
`config` parameter. A default makes the field optional to supply. Add a
description when the operator must choose a value in the Launchpad. In
Python, pass a `RunConfig` that maps the op name to the config model.
In a run configuration file, put the fields under the op's `config` key.
A `ConfigMapping` can expose one small job-level interface and expand it
to multiple op settings. Use a partition when you also need a stable unit
of historical tracking.
[Run configuration](https://dagster.io/docs/guides/operate/configuration/run-configuration)
· [Job configuration mapping](https://dagster.io/docs/guides/build/jobs/op-jobs#config-mapping)
· [Partitions and other work units](build-work-units.md)
