# TFX InfraValidator

InfraValidator is a TensorFlow Extended pipeline component that starts a temporary server with a candidate SavedModel. It checks loading and can send sample requests before a pipeline publishes the model. Its recorded decision is called an infrastructure blessing.

- [Can we upgrade the server?](validation.md) Choose the environment, trace a shared loading deadline and count attempts when one of two server versions fails. See how the result reaches Pusher.
- [Did the check exercise our endpoint?](requests.md) Follow examples into Predict requests, diagnose an incompatible tensor shape before startup and have Pusher publish the model containing warmup records.
- [Which behavior was checked?](sources.md) Compare the guide with the tagged executor and request builder, including how TFX counts retries and selects a data split.

For the export itself see [SavedModel](../tensorflow-savedmodel/index.md). For other checks before release see [MLOps](../../guides/mlops/index.md).
