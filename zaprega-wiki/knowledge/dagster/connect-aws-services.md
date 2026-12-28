# Choose the Dagster integration point for AWS

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Choose where AWS enters the workflow

| Need | Integration point |
| --- | --- |
| Start the Dagster run as an ECS task | Configure `EcsRunLauncher`. This places one Dagster job run in ECS. |
| Place each Dagster step in an ECS task | Choose `ecs_executor` on the job. Set step resources on the op tags or use execution config for shared defaults. Its `max_concurrent` is per run. |
| Start an existing external workload from one asset | Use a [Pipes client](connect-external-compute.md#choose-a-native-remote-client) from the step. The worker runs its own code and can report events back to the parent Dagster run. |
| Query a service or move an object | Inject a resource such as `AthenaClientResource`, `RedshiftClientResource` or `S3Resource`. |

The ECS launcher, executor and Pipes client solve different parts of execution. This AWS library reference does not list an AWS Batch run launcher, step executor or Pipes client. Treat Batch as a separate provider boundary when using this edition of the docs. [AWS library reference](https://dagster.io/docs/integrations/libraries/aws/dagster-aws) · [AWS external pipelines](https://dagster.io/docs/integrations/external-pipelines/aws)

## Choose what to persist

Use `S3Resource.get_client()` when an asset controls its file format, key and write. Use `S3PickleIOManager` when Dagster should save and load Python objects across worker processes. Give each worker access to the bucket. The documented asset path is keyed by asset and overwritten by subsequent materializations. Op output paths also contain the run ID and step key. For historical data reads, confirm how the output is versioned independently of the event log. [S3 integration](https://dagster.io/docs/integrations/libraries/aws/s3) · [S3 reference](https://dagster.io/docs/integrations/libraries/aws/dagster-aws#s3)

Use `S3ComputeLogManager` in the instance configuration to persist step stdout and stderr. This has a different purpose from carrying external Pipes messages through S3 or CloudWatch. The standalone `cloudwatch_logger` integration page marks its logging API deprecated. [S3 and Pipes reference](https://dagster.io/docs/integrations/libraries/aws/dagster-aws) · [CloudWatch logger](https://dagster.io/docs/integrations/libraries/aws/cloudwatch)

## Choose a service API and configuration style

- Use the Athena resource for SQL over objects registered with Athena, or the Redshift resource for SQL queries against a Redshift cluster. The RDS resource separately exposes the RDS management API and the Aurora RDS Data API. [Athena](https://dagster.io/docs/integrations/libraries/aws/athena) · [Redshift](https://dagster.io/docs/integrations/libraries/aws/redshift) · [RDS reference](https://dagster.io/docs/integrations/libraries/aws/dagster-aws#rds)
- Use the Secrets Manager resource for individual secret lookups or a configured set. Use the Parameter Store resource for named, tagged or path-based parameters. Both examples also offer temporary environment injection. Keep credential values outside source control. [Secrets Manager](https://dagster.io/docs/integrations/libraries/aws/secretsmanager) · [System Manager Parameter Store](https://dagster.io/docs/integrations/libraries/aws/ssm)
- Use `ECRPublicResource` if the integration needs an ECR Public login password. The example documents that client specifically. [ECR](https://dagster.io/docs/integrations/libraries/aws/ecr)
- Use Pythonic resources directly when they fit the project. AWS resource components can wrap them in YAML and share a credentials component across services. The reference marks the components preview. Compare class names with the library reference before scaffolding. The file-manager component name differs between the overview and API reference. [AWS resource components](https://dagster.io/docs/integrations/libraries/aws/component) · [AWS library reference](https://dagster.io/docs/integrations/libraries/aws/dagster-aws#components)

Some short integration examples show older APIs. The Glue service page shows separate `job_name` and `arguments` parameters with type suppressions. The AWS reference and full external-pipeline guide use `start_job_run_params` for the Boto API request. The EMR service example still shows `emr_pyspark_step_launcher`, which the library reference marks superseded. With the documented `PipesEMRClient`, a call starts a cluster per invocation. [Glue service example](https://dagster.io/docs/integrations/libraries/aws/glue) · [Glue Pipes tutorial](https://dagster.io/docs/integrations/external-pipelines/aws/aws-glue-pipeline) · [EMR service example](https://dagster.io/docs/integrations/libraries/aws/emr) · [AWS library reference](https://dagster.io/docs/integrations/libraries/aws/dagster-aws)
