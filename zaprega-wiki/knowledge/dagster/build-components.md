# Generate and inspect definitions with components

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## What should I start with?

Use a built-in component if it already describes your tool and data
products. Run `dg list components` in the project environment and look at
the code location's Docs tab in `dg dev`. Use `dg scaffold defs` to
create an instance. A YAML instance names its component type and
attributes. Use `--format python` and `@component_instance` when you need
to instantiate it with Python objects. For repeated behavior that ordinary
definitions do not express concisely, implement a component whose
`build_defs` returns the assets, jobs or other Dagster definitions it owns.
[Adding component definitions](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/adding-component-definitions)
· [Creating a component](https://dagster.io/docs/guides/build/components/creating-new-components/creating-and-registering-a-component)

| Change needed | Start here |
| --- | --- |
| Modify group, tags, partition definition or another attribute on generated assets | Add a `post_processing.assets` entry in `defs.yaml`. Use a `target` selection to scope it. |
| Apply metadata consistently to a subtree of existing definitions | Add a `DefsFolderComponent` with that post-processing to the parent folder. |
| Calculate a YAML field using reusable logic | Supply a `@template_var` via `template_vars_module`. A variable can return a function for the template to call. |
| Change how a component executes | Subclass it and override the supported extension point, such as `execute`. |
| Run an existing Python script as an asset | Use `PythonScriptComponent`. Start with process logs. Add Dagster Pipes in the script if you need structured results and metadata. |
| Generate a pattern that only one folder uses | Use an inline component near its configuration. Register a component type when other projects or folders should discover it by name. |

[Component post-processing](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/post-processing-components)
· [Folder attributes](https://dagster.io/docs/guides/build/assets/metadata-and-tags/adding-attributes-to-assets)
· [Template logic](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/using-template-udfs)
· [Subclassing](https://dagster.io/docs/guides/build/components/creating-new-components/subclassing-components)
· [Python scripts](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/python-script-component-tutorial)
· [Inline components](https://dagster.io/docs/guides/build/components/creating-new-components/creating-an-inline-component)

Keep one partition definition for assets that share an execution step.
Update the step's computation to use the partition context when assigning
partitions through post-processing. For a YAML environment variable,
use the `env` template scope and declare its name under
`requirements.env`. Inspect required settings with `dg list env`.
[Partitions in components](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/using-partitions)
· [Environment variables in components](https://dagster.io/docs/guides/build/components/using-environment-variables-in-components)

Review the generated assets and edges with `dg list defs` or the UI.
For a project test, load only the relevant component with
`ComponentTree.for_project` and build its definitions at the component
path. For a component library, `create_defs_folder_sandbox` can test
scaffolding and loading in a temporary definitions folder. Assert what
a configuration produces, then materialize a representative output.
[Testing component definitions](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/testing-component-definitions)
· [Testing component implementation](https://dagster.io/docs/guides/build/components/creating-new-components/testing-your-component)

## What if the graph depends on a manifest or external service?

Use a state-backed component when definition discovery requires remote
metadata or a generated manifest. The component writes the discovery
state once and builds definitions from the saved state. This keeps code
servers and workers from repeating the discovery on every import.

- **Local filesystem** is the default for bundled state-backed components
  since 1.13. Refresh in the project directory with
  `dg utils refresh-defs-state` and include `.local_defs_state` in the
  deployed image. Use it when the graph should travel with the image.
- **Versioned state storage** supports refreshing the graph without
  building a new image. OSS reads the latest state at code-location
  reload and needs a configured backend. Dagster+ pins state versions to
  the code location and has a refresh operation to pick up the latest.
- Development commands can fetch new component state by default.
  `refresh_if_dev: false` keeps those commands using existing state.
  Run the CI refresh once in each project directory.

Check the state key, version and refresh time in the code location
before drawing conclusions about the resulting graph. Hosted app-managed
component instances can be edited in the Dagster+ UI as a preview feature.
Their settings live in the service. Source-backed component instances
are read-only there.
[State-backed components](https://dagster.io/docs/guides/build/components/state-backed-components)
· [Refreshing state in CI](https://dagster.io/docs/guides/build/components/state-backed-components/managing-state-in-ci-cd)
· [UI management preview](https://dagster.io/docs/guides/build/components/managing-components-in-the-ui)
