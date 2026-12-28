# Choose a Dagster version and check a disputed example

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

A stable manual includes experimental features and old release notes. Before depending on an example, identify the installed package, the status of the symbol and the process that uses it. A code location can have different libraries from the webserver. Check both environments.

## What can change

| Surface | Dagster's published compatibility policy | Practical choice |
| --- | --- | --- |
| Public stable core | Stable across the same major version. Look for top-level exports and documented public members. | Prefer these interfaces. Treat private imports in examples as implementation details. |
| Superseded or deprecated stable core | Superseded means a better option exists. Deprecated means removal is planned. The major-version commitment still applies to stable APIs. | Use the recommended replacement in new work. Plan removal of deprecated calls before the next major upgrade. |
| Beta | A minor release can break the API. A patch can change behavior. | Exercise the behavior that matters on the pinned version. |
| Preview | Even a patch may break it. Dagster advises against production reliance. | Keep an alternative for any required behavior. |
| Integration on the 0.x track | Minor changes can break callers. Stable patches within a minor should be compatible. | Look up the paired version in the release heading and check installed requirements. |

Sources are the [release policy](https://dagster.io/docs/about/releases), [API lifecycle](https://dagster.io/docs/api/api-lifecycle) and [changelog](https://dagster.io/docs/about/changelog). For example, 1.13.35 pairs with libraries on 0.29.35. Individual packages can use different tracks.

The guarantee concerns public interfaces. Also check runtime, dependencies, storage and default configuration. The release policy describes Python removal at a convenient non-patch release, yet [1.13.30](https://dagster.io/docs/about/changelog) records the drop of Python 3.10. The 1.13.35 core package metadata inspected locally requires Python 3.11 through 3.14. A provider library can narrow that range.

## Upgrade a working project

Work forward through the [upgrade guide](https://dagster.io/docs/migration/upgrading)
from the installed version. Identify database migrations and check which services
share the instance. Back up persistent state before a storage change.
Compare asset keys, partitions, dependencies and check selections before and
after loading the new definitions. Try a successful run and a failure with
the intended executor. These tests target different changes.

| Crossing this version | What to inspect |
| --- | --- |
| 1.0 to 1.4 | Older examples use solids and pipelines. Use ops and jobs. The UI service previously called Dagit became `dagster-webserver`. |
| 1.7 to 1.9 | Check merged Kubernetes settings, instance database migrations and Pydantic 2 dependencies. An old example can load yet resolve to different worker settings. |
| 1.12 | A custom executor now has to handle resource initialization failures explicitly. An unhandled failure can leave a run marked as started. Built-in executors include the handling. See also [freshness defaults](build-operate.md). |
| 1.13 | Pass external `AssetSpec` objects to `Definitions`. Put dependencies in a sequence. Use `resolve_all_asset_specs()`, and use `load_component` or `build_defs` on the component context. Check custom translator signatures and asset keys. |

Even within 1.13, read the [patch notes](https://dagster.io/docs/about/changelog).
Since 1.13.26, select and install the [dbt engine](connect-dbt.md) explicitly.
In 1.13.35 the Helm chart's internal Redis switched to version 7.
An older image cannot read the rewritten data. Check recovery from a backup
before depending on a chart rollback. For dynamic jobs, this patch also
fixes retries that omitted steps which had yet to start. Test those keys
alongside a previously failed key.

## Resolve conflicting instructions

1. Reproduce in a small project with the same entry point. Record package versions and the selected job or asset keys. Compare the event log to what the UI displays. The [local trial](trial.md) shows why the launch path matters.
2. Check the [API signature](https://dagster.io/docs/api) for the actual class or method. Look up the change between versions in the [changelog](https://dagster.io/docs/about/changelog). For example, 1.7 deprecated an older freshness API. 1.12 promoted the new freshness policy. Searching only for the name can lead to the wrong generation.
3. For an unresolved discrepancy, check the installed source or a tagged release. A working snippet can still omit important behavior. Dagster's [example testing guidance](https://dagster.io/docs/about/contributing-docs/formatting-style) says the minimum test attempts to load the Python files. Verify outputs and failures separately.

For help, remove secrets and private records from a reproducer. Include expected and actual behavior, versions and the smallest triggering input. Use a focused discussion thread or a GitHub issue. Discuss larger core changes first. See [community expectations](https://dagster.io/docs/about/community) and the [contribution guide](https://dagster.io/docs/about/contributing).

For a documentation correction, identify whether the claim lives in narrative text, a referenced example, or a generated reference. Dagster builds reference pages from Python docstrings and reStructuredText declarations via Sphinx. In an upstream development checkout, rebuild those pages with `yarn build-api-docs` from the docs directory before checking the site with `yarn start`. A full `yarn build` checks links. See [building the docs](https://dagster.io/docs/about/contributing-docs) and [choosing a content type](https://dagster.io/docs/about/contributing-docs/content-model).

## Separate usage statistics from run evidence

Dagster describes OSS usage telemetry from the browser and backend. It says this excludes pipeline data and identifiable definition names. Backend telemetry logs live under `$DAGSTER_HOME/logs` or `~/.dagster/logs`. To opt out, set the following in `$DAGSTER_HOME/dagster.yaml`. See [telemetry](https://dagster.io/docs/about/telemetry).

```yaml
telemetry:
  enabled: false
```

This setting does not redact the samples and messages an application emits into its run records. Check [hosted data flows](deploy-hosted.md) before sending such records to Dagster+.
