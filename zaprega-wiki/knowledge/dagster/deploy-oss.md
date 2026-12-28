# Run Dagster locally or host the services yourself

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Keep the run history across restarts

Run `dg dev` from the project root for the local web UI, daemon and code location. Set `DAGSTER_HOME` to a persistent directory before starting it if you want to open the same run history later. Without that setting, development uses a temporary instance. Use the same instance for commands and the local web UI when you want them to see the same history. A development server has no built-in authentication or web security. [Run Dagster locally](https://dagster.io/docs/deployment/oss/deployment-options/running-dagster-locally), [Instance configuration](https://dagster.io/docs/deployment/oss/oss-instance-configuration)

## Decide which state each process needs

| Configuration | What it controls |
| --- | --- |
| `$DAGSTER_HOME/dagster.yaml` | Instance services such as run queues, launchers, event storage, raw log capture and retention. Share it across the webserver, daemon and workers. |
| `workspace.yaml` | How the webserver and daemon locate definition code. A separate gRPC code server can load user dependencies independently. |
| Run config | Settings for the job's executor, operations and resources. Use it for run-level choices such as execution parallelism. |
| I/O managers or asset code | The artifacts downstream steps need. Use storage each worker can read when they run in separate containers. |

The instance database records runs, structured events and automation ticks. Configure raw stdout and stderr separately with `compute_logs`. Neither setting stores the actual tables and files used as step inputs or outputs. Use a persistent I/O manager or explicit storage in your asset code. For a shared instance, use `dagster-postgres` and `storage.postgres`, with the database in UTC. Keep structured events needed for audit and collect raw compute logs in a shared location such as S3 or GCS. [OSS architecture](https://dagster.io/docs/deployment/oss/oss-deployment-architecture), [Instance configuration](https://dagster.io/docs/deployment/oss/oss-instance-configuration), [I/O managers](https://dagster.io/docs/guides/build/io-managers)

## Select a host

- On a single machine, run the webserver and daemon as services. The daemon evaluates schedules and sensors and drains the run queue. Check its heartbeat in **Deployment → Daemons**. Run one daemon per instance. Add webserver replicas when needed. [Machine service](https://dagster.io/docs/deployment/oss/deployment-options/deploying-dagster-as-a-service), [Daemon](https://dagster.io/docs/deployment/execution/dagster-daemon)
- For Docker Compose, build a host image for the webserver and daemon and a user-code image per code location. Point the workspace at the code servers and set `DAGSTER_CURRENT_IMAGE` where the Docker launcher must reuse a code location's image. Supply the workers with the same instance database and accessible artifact storage. [Docker deployment](https://dagster.io/docs/deployment/oss/deployment-options/docker)
- On AWS, the guide pairs EC2 or ECS hosting with RDS for run history and S3 for outputs. On GCP, its counterparts are Compute Engine, Cloud SQL and Cloud Storage. Keeping the database in the cloud does not require the webserver to run there. The processes still need database network access. [AWS](https://dagster.io/docs/deployment/oss/deployment-options/aws), [GCP](https://dagster.io/docs/deployment/oss/deployment-options/gcp)
- On Kubernetes, the Helm chart provisions the webserver, daemon and code locations. The chart generates instance and workspace files. Use the user deployments subchart separately if infrastructure and code need independent release cycles. For a database schema upgrade, check the version-specific migration instructions. The Kubernetes guide calls for a database backup and a migration job before restoring webserver and daemon replicas. [Kubernetes](https://dagster.io/docs/deployment/oss/deployment-options/kubernetes/deploying-to-kubernetes), [Customization](https://dagster.io/docs/deployment/oss/deployment-options/kubernetes/customizing-your-deployment), [Migration](https://dagster.io/docs/deployment/oss/deployment-options/kubernetes/migrating-while-upgrading)

## Choose the scope of Kubernetes changes

Helm's `k8sRunLauncher.runK8sConfig` applies instance-wide. The job-level `dagster-k8s/config` tag changes the run pod. For every step pod, use the executor's `step_k8s_config`. Use the same tag on an individual op or asset for per-step customization with a compatible executor. The default merge combines dictionaries and lists and gives more specific scalar settings precedence. Use `SHALLOW` when you need the more specific setting to replace an entire top-level key. To avoid pod startup time for short steps, run multiple steps in the same pod. [Kubernetes configuration](https://dagster.io/docs/deployment/oss/deployment-options/kubernetes/customizing-your-deployment#specifying-custom-kubernetes-configuration), [Run workers](deploy-run-workers.md)
