# TensorFlow SavedModel

A SavedModel packages TensorFlow computations with the state they use. A recipient can run a trained model without rebuilding it from the author's Python classes. A serving system finds operations by name.

- [What must travel with the model?](export.md) Choose between a training checkpoint, a Keras model and an inference export. Trace what ships with a text classifier and check what survives for fine-tuning.
- [Why does Python work while a client fails?](signatures.md) Separate missing traces from missing endpoints, see how adding a method can remove a default and inspect a batch call with `saved_model_cli`.
- [Which guide examples depend on the release?](sources.md) Check the Keras export advice, automatic signature discovery and the 2 GB protobuf workaround against the editions examined.

For a test on the target server, see [TFX InfraValidator](../tfx-infravalidator/index.md). For the wider release decision, see [MLOps](../../guides/mlops/index.md).
