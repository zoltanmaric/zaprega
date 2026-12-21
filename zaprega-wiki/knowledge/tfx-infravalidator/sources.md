# InfraValidator sources and coverage

Read [The InfraValidator TFX Pipeline Component](https://www.tensorflow.org/tfx/guide/infra_validator), updated 6 September 2024, in full on 17 December 2026. [Validation](validation.md) covers the sandbox, environment matching, ServingSpec, ValidationSpec and the Evaluator and Pusher example. [Requests](requests.md) covers both modes, RequestSpec, warmup and the Predict limitation.

## TFX 1.15.0 source checks

- The guide's comment describes `num_tries` as retries. The [loop](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L337-L371) counts total attempts per binary, including the first. Graceful shutdown propagates immediately.
- [Request construction](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/request_builder.py#L71-L93) reads selected signatures and samples before [validation starts](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L271-L307). The [Predict input test](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/request_builder.py#L276-L301) checks count, dtype and exact shape. The input check alone cannot prove that the bytes contain the features the graph expects.
- [Startup and query](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L380-L410) check readiness and request success. No expected prediction enters this call.

- The [standard Pusher's source selection](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/pusher/executor.py#L119-L136) prefers the model input and otherwise checks the InfraBlessing for the warmup copy the article says can be pushed.

The article defines the scope. Linked sample pipelines and platform manuals were outside the review. The examples trace source logic. No server, pipeline, load test or warmup benchmark ran.

[InfraValidator questions](index.md)
