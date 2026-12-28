# Use the Dagster CLI at the local or hosted boundary

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Find the right command before opening the UI

| Need | Command |
| --- | --- |
| Start a new project or a multi-project workspace | `create-dagster project` or `create-dagster workspace`. |
| Check whether the definitions load | `dg check defs`. Use `dg check yaml` to validate component YAML against its schema and `dg check toml` for project configuration. |
| Inspect declared dependencies without running compute | `dg list defs --json`. To inspect a component's YAML inputs, use `dg utils inspect-component COMPONENT_TYPE --defs-yaml-schema`. |
| Show the local project and saved runs | `dg dev`. Set `DAGSTER_HOME` to the intended persistent instance. In a workspace root, `dg dev` serves all projects. In a project directory it serves that project. |
| Run directly in local development | Use `dg launch --job NAME` or `dg launch --assets SELECTION`. Add `--partition KEY` for one partition. |
| Launch via an OSS instance's configured launcher | Use the UI or `dagster job launch`. See [execution boundaries](api-execution.md). |
| Launch a run in Dagster+ | `dg api run launch --location <location> --job <job>`. Use repeated `--asset-key` values instead of naming a job for specific assets. |
| Serve a read-only UI for an OSS instance | `dagster-webserver --read-only` disables mutations such as launching runs. Use an access-controlled network if the UI contains private content. |

[Scaffold a project](https://dagster.io/docs/api/clis/create-dagster), [Local commands](https://dagster.io/docs/api/clis/dg-cli/dg-cli-reference), [Utilities](https://dagster.io/docs/api/clis/dg-cli/dg-utils), [OSS services and legacy commands](https://dagster.io/docs/api/clis/cli), [Dagster+ commands](https://dagster.io/docs/api/clis/dg-cli/dg-api)

## Does dg launch test the configured launcher?

The [job execution guide](https://dagster.io/docs/guides/build/jobs/job-execution)
describes an asynchronous launch. The [CLI reference](https://dagster.io/docs/api/clis/dg-cli/dg-api)
describes local execution. In [1.13.35](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/libraries/dagster-dg-cli/dagster_dg_cli/cli/launch.py#L74-L99),
`dg launch` calls the direct job execution or asset materialization command.
Both use `execute_job`. Steps can still run in separate processes.
Use Launchpad or `dagster job launch` to test instance routing and UI
recovery. The [local trial](trial.md) compared
the two `dagster job` commands. We inspected the `dg` code separately.

For `--partition-range START...END`, all selected assets must explicitly
support `BackfillPolicy.single_run()`. For a backfill that needs several
runs, use the UI with a running daemon. See the [asset command](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/dagster/dagster/_cli/asset.py#L159-L211)
and [job command](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/dagster/dagster/_cli/job.py#L399-L516).

## Resolve the project and interpreter first

`dg` discovers project and workspace config by walking up from the current directory. Use `--target-path` to select another context. A project declares its root Python module under `[tool.dg.project]` in `pyproject.toml`, while a workspace lists its projects in `dg.toml`. Application flags override project or workspace settings, which override the user's defaults. A project inside a workspace gets application settings from the workspace. If using a virtual environment outside the project, set `DG_PROJECT_PYTHON_EXECUTABLE` in the project root's `.env`. The `dg` configuration guide says the shell environment does not supply that override. [CLI configuration](https://dagster.io/docs/api/clis/dg-cli/dg-cli-configuration)

## Inspect a hosted run from the terminal

Use `dg plus login` for browser login or the configured environment variables for automation. Confirm the organization, region and deployment before using `dg api`. For example, `dg api asset get-events` filters materialization and observation events by partition, `dg api run get-events` filters structured events, and `dg api run get-logs` reads captured stdout and stderr. These represent different records. If an automated call needs stable output, request `--json` and inspect `--response-schema` for that command. The 1.13.35 changelog documents a 60-second timeout for `dg api` requests. [Configuring Dagster+](https://dagster.io/docs/api/clis/dg-cli/configuring-dagster-plus), [Dagster+ API commands](https://dagster.io/docs/api/clis/dg-cli/dg-api), [Changelog](https://dagster.io/docs/about/changelog)

Use `dg plus deploy configure` to scaffold hosted CI, and use the separate `start`, `build-and-push` and `finish` commands when you need control over the deployment steps. If your CI built the image, register its tag with `set-build-output` instead. Set `--deployment-type` explicitly when you need to choose between a full deployment and a branch preview, since the CLI can infer the type from Git. [Deployment commands](https://dagster.io/docs/api/clis/dg-cli/dg-plus#deploy), [Branch review](deploy-branches.md)

For new work, start with `dg`. Check [compatibility and replacements](releases.md)
when maintaining the older [Cloud CLI](https://dagster.io/docs/api/clis/dagster-cloud-cli).
