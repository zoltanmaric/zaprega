# Choose where runs and steps execute

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Which setting moves work to another machine?

The run coordinator decides **when** to launch a run. The run launcher creates the run worker, which traverses the execution plan. The executor decides **where each step** runs. Change the launcher to move whole runs into separate containers. Change the executor to distribute steps. In OSS, configure the coordinator and launcher in `dagster.yaml`. Set the executor on a job or in its run configuration. [Execution flow](https://dagster.io/docs/deployment/oss/oss-deployment-architecture#job-execution-flow), [Run launchers](https://dagster.io/docs/deployment/execution/run-launchers)

| Need | Start here |
| --- | --- |
| Run each job on the code server's node | `DefaultRunLauncher` starts a local process for each run. |
| Put each run in a container | Choose `DockerRunLauncher`, `K8sRunLauncher` or `EcsRunLauncher` for the corresponding platform. |
| Give an expensive step its own resources | Use a step executor such as `k8s_job_executor` or `ecs_executor`. ECS requires a run launched through `EcsRunLauncher`. Use `op_tags` on an asset to supply step-level ECS CPU or memory. |
| Distribute the body of one compute function | Invoke Dask or Spark inside the op. The Dagster Dask executor sends individual steps to workers and each op body still runs on one worker. |
| Reuse an existing distributed task queue | The Celery executor submits one task per step and supports queues and priorities. Its workers need the same job code and instance configuration, a broker, and shared storage for step outputs. |

[Run launchers](https://dagster.io/docs/deployment/execution/run-launchers), [AWS deployment](https://dagster.io/docs/deployment/oss/deployment-options/aws), [Dask](https://dagster.io/docs/deployment/execution/dask), [Celery](https://dagster.io/docs/deployment/execution/celery)

The AWS deployment guide covers ECS tasks for runs and steps. For an existing AWS Batch workload, use the [AWS integration inventory](connect-aws-services.md) to check which boundaries the library covers. The documented launcher and executor do not target Batch. When an op calls a separate batch service, the Dagster launcher and executor still determine where its orchestration code runs. [AWS deployment](https://dagster.io/docs/deployment/oss/deployment-options/aws), [Run launchers](https://dagster.io/docs/deployment/execution/run-launchers)

## Which limit applies to a busy queue?

Use `QueuedRunCoordinator` and an active daemon for a deployment-wide run limit. Use a run tag limit for a subset of runs that compete for a resource. For example, with a limit of one run tagged `team: reports`, the daemon can launch an unrelated third run while a second reports run waits. Set `dagster/priority` to an integer string to change the order of eligible runs. Higher values go first, and equal values ordinarily follow submission order. A pool at capacity can affect dequeue order. Use the executor's limit for steps **within one run**, such as `max_concurrent` for the ECS executor. [Run coordinators](https://dagster.io/docs/deployment/execution/run-coordinators), [Queue priority](https://dagster.io/docs/deployment/execution/customizing-run-queue-priority), [ECS executor](https://dagster.io/docs/deployment/oss/deployment-options/aws#launching-steps-as-ecs-tasks)

## What happens when a worker dies?

| Failure | Mechanism | What to keep |
| --- | --- | --- |
| A step encounters a transient error | Set an op or asset retry policy. This repeats the step within its run. | Make the step safe to repeat and give it a bounded retry budget. |
| An entire run fails | Enable OSS run retries in `dagster.yaml` or configure their defaults in Dagster+. A retry creates a new run. | The default `FROM_FAILURE` strategy reads saved outputs from prior successful steps. Use shared I/O that the new worker can read. |
| An asset run is interrupted after some assets persist | For infrastructure interruptions, consider `FROM_ASSET_FAILURE` together with `retry_on_asset_or_op_failure: false`. | The strategy uses recorded asset materializations to skip assets already produced. |
| The run worker crashes | Run monitoring can fail the run or resume the same run with a new worker. | The monitoring guide lists matched Kubernetes and Docker launcher and executor pairs for resume. The 1.13.25 changelog also adds ECS run resumption. In `dagster-aws` 0.29.35, the ECS launcher implements resume by starting a replacement task with `ResumeRunArgs`. The default launcher lacks crash detection. |
| A run hangs | Use run monitoring and set `dagster/max_runtime` on the job or run in seconds. Use `run_monitoring.max_runtime_seconds` for a deployment default. | Choose a limit from observed runtimes. Startup and cancellation have separate timers. |

[Op retries](https://dagster.io/docs/guides/build/ops/op-retries), [Run retries](https://dagster.io/docs/deployment/execution/run-retries), [Run monitoring](https://dagster.io/docs/deployment/execution/run-monitoring), [Job timeouts](https://dagster.io/docs/deployment/execution/job-timeouts), [1.13.25 changelog](https://dagster.io/docs/about/changelog), [ECS launcher source](https://github.com/dagster-io/dagster/blob/1.13.35/python_modules/libraries/dagster-aws/dagster_aws/ecs/launcher.py#L501-L543)

If both op and run retries handle the same failure, each new run resets the step's retry count. Set `run_retries.retry_on_asset_or_op_failure: false` to reserve automatic run retries for infrastructure failures. When using step-level slots, set `run_monitoring.free_slots_after_run_end_seconds` explicitly if the daemon should reclaim slots from aborted runs. The 1.13.35 monitoring page shows 300 seconds in its example and elsewhere describes automatic cleanup as unset by default. [Run retries](https://dagster.io/docs/deployment/execution/run-retries#combining-op-and-run-retries), [Local default settings](verification.md) · [Slot cleanup](https://dagster.io/docs/deployment/execution/run-monitoring#freeing-concurrency-slots-after-run-completion)

UI, schedules, sensors and `dagster job launch` use the launch path. `dagster job execute` and Python `execute_job` use direct execution. For recovery checks intended to reflect deployment behavior, start a launched run and verify that a successor can read prior outputs. The [local review trial](trial.md) observed different re-execution behavior after direct and launched runs. [Launch semantics](https://dagster.io/docs/deployment/execution/run-launchers)
