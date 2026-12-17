# Which models used a suspect dataset?

Suppose two models belong to the same experiment. Model A came from a fit on day 1 and model B from a fit on day 2. A correction arrives for day 1. [Experiment membership](store.md) gives two candidates. The events determine which connections the writer recorded.

## Read the event before following it

The [training example, steps 5 and 7](https://www.tensorflow.org/tfx/guide/mlmd#integrate_ml_metadata_into_your_ml_workflows), writes `DECLARED_INPUT` and `DECLARED_OUTPUT`. A completed run with these events identifies its declared data and model. A consumer filtering exclusively for `INPUT` and `OUTPUT` would miss both links.

The [1.15.0 event schema](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/proto/metadata_store.proto#L238-L277) gives reported inputs and outputs their own codes. It also distinguishes internal artifacts and pending outputs. An optional path of keys or indices can identify a role such as the first training shard. These are the writer's assertions. If a reader silently substituted a different shard, the declaration alone cannot reveal it.

## Trace in either direction

Use the [event lookups](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/metadata_store/metadata_store.py#L1882-L1935) and keep the event type at each step. For this example assume the writer recorded actual use with `INPUT` and `OUTPUT`.

- **From model A.** Call `get_events_by_artifact_ids` with A's ID. Follow its output event to the fit. Call `get_events_by_execution_ids` for that fit and collect its inputs. If the fit read transformed data, repeat from that artifact to find the original day.
- **From day 1.** Find executions that took that artifact as input. Collect their outputs and repeat downstream. If only A is reachable, flag A for review. If B used a shared transform fitted on both days, B is also reachable even though its training rows came from day 2.

Missing links leave the impact uncertain. To decide whether customers saw the result, continue to the publication and serving records. Training alone gives no deployment date.

## Can a previous result be reused?

The [guide's reuse example](https://www.tensorflow.org/tfx/guide/mlmd#mlmd_functionality) suggests finding a previous execution with the same inputs. Treat the match as a candidate. For example, two fits can read the same artifact but use different learning rates. Check the recorded parameters, code version, completion and availability of the output before reusing it. If the artifact URI was overwritten and no revision was retained, matching the path cannot establish equivalent inputs.
