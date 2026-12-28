# Choose a Dagster+ deployment and check what it receives

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Which part does Dagster manage?

| Model | Control plane | Code and compute |
| --- | --- | --- |
| OSS | You run the webserver, daemon and instance storage. | Your launcher and executor place the run and its steps. |
| Dagster+ Hybrid | Dagster manages the UI, APIs, metadata and orchestration backend. | Your agent polls the service and launches code servers and runs in your environment. |
| Dagster+ Serverless | Dagster manages the control plane. | Dagster also packages and runs your code and can access its inputs and credentials. |

[OSS architecture](https://dagster.io/docs/deployment/oss/oss-deployment-architecture), [Dagster+ Hybrid architecture](https://dagster.io/docs/deployment/dagster-plus/hybrid/architecture), [Serverless security](https://dagster.io/docs/deployment/dagster-plus/serverless/security)

The manual recommends Serverless for light in-process computation or coordinating other systems. An isolated run has 4 vCPUs, 16 GB of RAM and 128 GB of ephemeral disk in the published limits. Hybrid can fit larger compute, customized infrastructure or a private execution boundary. For small jobs where startup latency dominates, Dagster+ can run a job in a separate process within its standing code server. That process shares resources with automation and other code server work. Prefer isolated runs for heavy work. [Serverless limits](https://dagster.io/docs/deployment/dagster-plus/serverless#limitations), [Run isolation](https://dagster.io/docs/deployment/dagster-plus/run-isolation)

## What leaves a Hybrid environment?

The agent connects outbound to the hosted control plane. The service stores definition details, run and event history, and materialization metadata. If you emit preview rows, text, file links, or column lineage as metadata, those values can enter the control plane. Default configuration also uploads raw stdout and stderr. Check the [compute log and error controls](https://dagster.io/docs/deployment/dagster-plus/management/managing-compute-logs-and-error-messages) before adding sensitive values to events or logs. Disabling raw log upload does not remove definition or materialization metadata. [Hybrid metadata](https://dagster.io/docs/deployment/dagster-plus/hybrid/architecture#metadata), [Hybrid run traffic](https://dagster.io/docs/deployment/dagster-plus/hybrid/architecture#runs)

Dagster documents EU control-plane hosting in `eu-north-1` for Hybrid and Serverless. Serverless jobs in EU organizations also run in the EU. For Serverless, the manual describes an automatic replacement of the default filesystem I/O manager with Dagster+-managed storage, and says regulated data requires another storage arrangement. The HIPAA setup page specifies a separate agreement and coordination with Dagster to disable the default manager. A region choice does not establish approval for specific data. [Dagster+ EU](https://dagster.io/docs/deployment/dagster-plus/dagster-plus-eu), [Serverless I/O management](https://dagster.io/docs/deployment/dagster-plus/serverless/security#io-management-in-serverless), [HIPAA setup](https://dagster.io/docs/deployment/dagster-plus/serverless/hipaa)

## Choose a code and release boundary

Use a code location per independently deployed project or dependency boundary. A Dagster+ location loads from one Python package or file. The deployment uses registered code locations, while OSS uses its workspace file. For containerized Hybrid agents, make the code image accessible to the agent in your own registry. On Serverless, packages can deploy as Python executables (PEX) over a base image. A custom base image or Docker deployment supports non-Python dependencies and more control over the build. Check the current package Python requirements before selecting a runtime. The Serverless runtime page's 3.9 through 3.13 list includes versions older than the Dagster 1.13.30 minimum of Python 3.11. [Code requirements](https://dagster.io/docs/deployment/dagster-plus/code-requirements), [Serverless runtime](https://dagster.io/docs/deployment/dagster-plus/serverless/runtime-environment), [Changelog](https://dagster.io/docs/about/changelog)

In Hybrid, put run sizing at the correct layer. More agent CPU helps polling and launching, while more code server memory helps load definitions and evaluate automations. Increase run worker capacity when a compute-heavy job exhausts its container. Upgrade agents before code locations. For ECS, `container_context.yaml` distinguishes code server resources from run resources and can set task roles, environment injection or sidecars. Use the CloudFormation guide for an agent in a new or existing VPC. [Hybrid deployment](https://dagster.io/docs/deployment/dagster-plus/hybrid), [ECS configuration](https://dagster.io/docs/deployment/dagster-plus/hybrid/amazon-ecs/configuration-reference)

For recurring production with separate permissions, use a full deployment. Save the current settings before modifying them with `dg api deployment settings set`. The command replaces all configured settings, so omitted values revert to defaults. Use a [branch deployment](deploy-branches.md) for a PR preview. [Managing full deployments](https://dagster.io/docs/deployment/dagster-plus/deploying-code/full-deployments/managing-full-deployments)
