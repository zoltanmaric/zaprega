# Query Dagster runs or report work from another system

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Use the interface that matches the task

| Task | Interface |
| --- | --- |
| Submit a named job from Python or poll a run's status | Use `dagster_graphql.DagsterGraphQLClient`. Its calls are synchronous. Supply both repository location and repository name when the job name appears in several locations. |
| Query definition structure, filter historical runs, fetch events or cancel a run | Use GraphQL. Open the `/graphql` page on your webserver to inspect the live schema. Dagster documents supported queries but much of the schema serves the UI and can change. |
| Report an update from a pipeline that runs outside Dagster | POST an asset event to the REST endpoint on the target deployment. |
| Report an external asset event from inside Dagster | Call `context.instance.report_runless_asset_event(...)` when the event should target the current instance without starting a run. |

[Python client](https://dagster.io/docs/api/graphql/dagster-graphql), [GraphQL](https://dagster.io/docs/api/graphql), [REST API](https://dagster.io/docs/api/rest-api), [External asset instance API](https://dagster.io/docs/api/dagster/external-assets-instance-api)

## Retrieve evidence by run ID

For multiple runs, query `runsOrError` with `limit`, `cursor` and an optional `RunsFilter` by job, run ID, status or tags. Include `__typename` to distinguish success from a typed error. Inspect `runConfigYaml`, status and timestamps for the recorded execution. To get raw logs, use `logsForRun` to find the `LogsCapturedEvent` that contains the step key, then send its `logKey` to `capturedLogsMetadata` for the stdout and stderr links. An executor can capture several steps under one log key. [Run queries](https://dagster.io/docs/api/graphql#get-a-list-of-dagster-runs), [Log retrieval](https://dagster.io/docs/api/graphql#retrieve-stdoutstderr-logs-for-a-step)

In 1.13.35, `AssetNode.latestMaterializationByPartition` limits the aggregate number of queried partitions to 10,000. Split large queries into subsets. Keep the requested asset, partition and returned materialization run identifier together when you need to trace a specific result. [Changelog](https://dagster.io/docs/about/changelog)

For a Dagster+ GraphQL request, use HTTPS and include the deployment in the path, such as `/prod/graphql`. Supply a user token in `Dagster-Cloud-Api-Token` and explicit selectors. Check the region, deployment name, exact selectors and token role when a request returns `UnauthorizedError`. [GraphQL authorization troubleshooting](https://dagster.io/docs/deployment/troubleshooting/unauthorized-error-graphql-api)

## Choose what an external event claims

- Send `report_asset_materialization` when the external system wrote a value. Include its partition and data version if available. A downstream asset can then distinguish partitions and recorded versions.
- Send `report_asset_observation` when you inspected the value or saw a status change. Use metadata to record what you observed.
- Send `report_asset_check` when validation ran against an asset. Supply the asset key, check name and boolean `passed`. Include counts or other evidence in metadata.

Use a JSON array for a multipart asset key, in its defined order. Send the event only once the external operation reaches the state you are reporting. The REST success response is an empty JSON object. The event describes the update in Dagster's history. Use the external store for the artifact itself. [REST endpoints and parameters](https://dagster.io/docs/api/rest-api#available-apis), [External asset instance API](https://dagster.io/docs/api/dagster/external-assets-instance-api)
