# Why can I see the run but not load the model?

The [backend](https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/) holds searchable records. The [artifact store](https://mlflow.org/docs/latest/self-hosting/architecture/artifact-store/) holds files. Check the worker’s tracking and [registry destinations](ml-serving.md) and active workspace before comparing results with the UI. Then check whether you are looking for a [logged model under a run](ml-tracking.md). Then inspect the stored URI from the machine that must load it.

## Why did the server select a store and then exit?

The [backend guide](https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/#types-of-backend-stores) describes SQLite as the default. The [troubleshooting guide](https://mlflow.org/docs/latest/self-hosting/troubleshooting/#mlflow-uisdk-is-slow) describes files. With no backend URI, MLflow 3.18.2 [prints its selection](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/cli/__init__.py#L679-L684) before opening the store.

- In an empty working directory it selects `sqlite:///mlflow.db`.
- With existing experiment metadata such as `mlruns/0/meta.yaml` it selects `./mlruns`. The [file store rejects initialization by default](sources.md#storage-selection-and-startup), so [server startup fails](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/cli/__init__.py#L728-L740).

Prefer migrating to a database. If you must keep a legacy file store, set [`MLFLOW_ALLOW_FILE_STORE=true`](https://mlflow.org/docs/latest/self-hosting/migrate-from-file-store/#continue-using-the-filesystem-backend) in the process opening it. This opt-in covers both tracking and model registration. Both file stores are in maintenance mode.

[Importing file metadata](https://mlflow.org/docs/latest/self-hosting/migrate-from-file-store/#important-notes) into an empty SQLite database preserves file references. Keep the files accessible and explicitly select the new database. [Upgrading an existing schema](https://mlflow.org/docs/latest/self-hosting/migration/#migrating-the-database) is a separate operation. Back up first because a failed schema upgrade can leave partial changes.

## Who needs storage access?

| Experiment location | What to check on a second machine |
| --- | --- |
| Local file path | Does that path resolve to the same files on both machines? |
| Direct object URI such as `s3://…` | Can the client itself read the object? |
| `mlflow-artifacts:/…` | Can the client reach the proxy and can the server access its destination? Check the transfer mode below. |

**Listing works but the download fails.** In [presigned-only mode](https://mlflow.org/docs/latest/self-hosting/architecture/artifact-store/#presigned-only-server-mode), the server lists files but returns HTTP 403 for proxied byte transfers. The worker needs a compatible client and direct network access to the S3-compatible store via signed URLs. Download a model file from the serving worker to test both.

Changing to [proxy mode](https://mlflow.org/docs/latest/self-hosting/architecture/tracking-server/#tracking-server-artifact-store) leaves the old experiment location intact. A new run in the old experiment still uses the old route. Create a new experiment to test the proxy. The SQL store [saves the experiment root](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/store/tracking/sqlalchemy_store.py#L670-L677) and [derives each run path from it](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/store/tracking/sqlalchemy_store.py#L1082-L1092).

A [workspace move](https://mlflow.org/docs/latest/self-hosting/workspaces/configuration/#retargeting-experiment-artifact-roots) also preserves the root by default. Even with `--artifact-policy retarget`, only future writes change destination. Test an old model and a new one before retiring a bucket. Deleting a run also leaves its files recoverable until [garbage collection](https://mlflow.org/docs/latest/api_reference/cli.html#mlflow-gc).

## Who can still read the experiment?

With built-in authentication, check membership, administrator status, matching roles and the server default. The [workspace guide](https://mlflow.org/docs/latest/self-hosting/workspaces/permissions/#overview) describes workspace `USE` as granting access to every resource. In [3.18.2](sources.md), it grants membership and creation rights. A member may still read an experiment through the server’s default `READ`.

From 3.17, [explicit denial](https://mlflow.org/docs/latest/self-hosting/security/role-based-access-control/#permission-resolution) can override a broad grant. A non-admin with `EDIT` on all experiments and `DENY` on experiment 42 cannot open 42. A workspace administrator still can. Test with the affected identity and check direct bucket permissions separately.

## What does the UI telemetry switch cover?

The [UI setting](https://mlflow.org/docs/latest/community/usage-tracking/#opting-out-of-ui-telemetry) applies to that device. For the entire server UI, set `MLFLOW_DISABLE_TELEMETRY=true` on the server. Apply the [opt-out](https://mlflow.org/docs/latest/community/usage-tracking/#how-to-opt-out) separately to SDK processes. Usage telemetry is separate from the [application traces](traces.md) you choose to log.

[Serving checks](ml-serving.md) · [Sources and limits](sources.md)
