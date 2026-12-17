# Can we upgrade the server?

Suppose a team wants its current model to work on both the deployed TensorFlow Serving image and an upgrade. Configure both versions in [ServingSpec](https://www.tensorflow.org/tfx/guide/infra_validator#servingspec). A check against a moving tag such as `latest` only describes the image resolved for that run. Record which image each attempt used.

## What should match production?

Select the serving binary and platform separately. The guide describes local Docker and Kubernetes through KubeflowDagRunner in the pipeline's cluster and namespace. Match the production binary, then compare CPU, memory, accelerators and server configuration. If a local check uses more memory than the target container, it leaves startup under the target limit unresolved. A TensorFlow Serving run also gives little evidence about a browser or mobile runtime. See [environment choices](https://www.tensorflow.org/tfx/guide/infra_validator#how_does_it_work) and [platform limits](https://www.tensorflow.org/tfx/guide/infra_validator#limitations).

## What counts as a pass?

With [ValidationSpec](https://www.tensorflow.org/tfx/guide/infra_validator#validationspec) set to `max_loading_time_seconds=60` and `num_tries=3`, trace this hypothetical run.

| Image | Observed attempts | Result |
| --- | --- | --- |
| Current | Loads on the first attempt | Pass |
| Upgrade | Server startup takes 45 seconds. The model needs another 20 seconds each time. | Fails all three attempts |

The TFX 1.15.0 [executor](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L337-L410) starts one deadline per attempt. It passes that same deadline to the server readiness and model loading waits. The upgrade has only 15 seconds left once its server starts. Inspect the attempted server's logs before changing the limit. A longer deadline changes the startup time the test accepts.

Four attempts ran across the two images. [Every configured binary must pass](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L282-L298), so the combined result fails. If the upgrade instead succeeds on its second attempt, the combined result passes and no third attempt runs. Neither result measures sustained traffic capacity.

## Who stops publication?

In the guide's [pipeline wiring](https://www.tensorflow.org/tfx/guide/infra_validator#how_do_i_use_it), Evaluator checks predictive performance, while InfraValidator checks serving compatibility. Pusher consumes both blessings for the candidate. A good score cannot rescue the failed upgrade. Conversely, a model that always returns zero can answer every request successfully and still fail evaluation.

Check [what the server was asked to do](requests.md) before treating a pass as evidence for a particular operation.
