# Why can I see the run but not load the model?

The [backend](https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/) holds searchable records. The [artifact store](https://mlflow.org/docs/latest/self-hosting/architecture/artifact-store/) holds files. First check whether you are looking for a [logged model under a run](ml-tracking.md). Then inspect the stored URI from the machine that must load it.

## Which database did the server open?

With no backend URI, the [backend guide](https://mlflow.org/docs/latest/self-hosting/architecture/backend-store/#types-of-backend-stores) says SQLite and the [troubleshooting guide](https://mlflow.org/docs/latest/self-hosting/troubleshooting/#mlflow-uisdk-is-slow) says files. Both outcomes are possible. In 3.18.2 the [server](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/cli/__init__.py#L679-L684) checks the working directory. In an isolated [selector test](sources.md), an artifact directory alone gave `sqlite:///mlflow.db`. Adding `mlruns/0/meta.yaml` switched the default to `./mlruns`. Check the startup message before assuming an empty UI means lost experiments.

[Importing file metadata](https://mlflow.org/docs/latest/self-hosting/migrate-from-file-store/#important-notes) into an empty SQLite database preserves file references. Keep the files accessible and explicitly select the new database. [Upgrading an existing schema](https://mlflow.org/docs/latest/self-hosting/migration/#migrating-the-database) is a separate operation. Back up first because a failed schema upgrade can leave partial changes.

## Who needs storage access?

| Experiment location | What to check on a second machine |
| --- | --- |
| Local file path | Does that path resolve to the same files on both machines? |
| Direct object URI such as `s3://…` | Can the client itself read the object? |
| `mlflow-artifacts:/…` | Can the client reach the proxy and can the server access its destination? |

Changing to [proxy mode](https://mlflow.org/docs/latest/self-hosting/architecture/tracking-server/#tracking-server-artifact-store) leaves the old experiment location intact. A new run in the old experiment still uses the old route. Create a new experiment to test the proxy. The SQL store [saves the experiment root](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/store/tracking/sqlalchemy_store.py#L670-L677) and [derives each run path from it](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/store/tracking/sqlalchemy_store.py#L1082-L1092).

A [workspace move](https://mlflow.org/docs/latest/self-hosting/workspaces/configuration/#retargeting-experiment-artifact-roots) also preserves the root by default. Even with `--artifact-policy retarget`, only future writes change destination. Test an old model and a new one before retiring a bucket. Deleting a run also leaves its files recoverable until [garbage collection](https://mlflow.org/docs/latest/api_reference/cli.html#mlflow-gc).

## Who can still read the experiment?

With authentication enabled, [workspace grants](https://mlflow.org/docs/latest/self-hosting/workspaces/permissions/#overview) set a minimum. Giving a workspace member a weaker grant on one experiment cannot revoke workspace-wide `USE`. Check all matching roles and grant access to specific resources when a team needs only a subset. Also check direct bucket permissions for clients that bypass the proxy.

[Serving checks](ml-serving.md) · [Sources and limits](sources.md)
