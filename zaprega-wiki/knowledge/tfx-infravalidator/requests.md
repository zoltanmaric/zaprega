# Did the check exercise our endpoint?

A successful `LOAD_ONLY` run establishes that the model loaded. For `LOAD_AND_QUERY`, supply both an `examples` artifact and a [RequestSpec](https://www.tensorflow.org/tfx/guide/infra_validator#requestspec). In TFX 1.15.0 the [executor chooses the mode](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L271-L281) from those two inputs. After loading, it [sends requests only for a nonempty list](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L390-L398).

## Which records reach which operation?

Suppose an export has two signatures, `score` and `explain`. Select the graph tags and signature names in the TensorFlow Serving request configuration. Choose a data split explicitly. The [reader](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/request_builder.py#L163-L175) uses the first available split when omitted and rejects an unknown split.

If the builder reads ten records and selects only `score` with the Predict method, it builds ten requests with one record each. Selecting two compatible Predict signatures produces twenty. Neither case exercises a batch of ten. The [builder dispatches by method](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/request_builder.py#L259-L274) and [wraps each record separately](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/request_builder.py#L319-L327).

## Why did validation fail before startup?

For Predict, the guide's [example](https://www.tensorflow.org/tfx/guide/infra_validator#limitations) accepts a vector of serialized `tf.Example` records. The graph parses the features and calls the model. Compare three endpoints against the [input check](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/request_builder.py#L289-L301).

| Exported inputs | Builder result |
| --- | --- |
| One string tensor with shape `[None]` | Can build a request. Parsing can still fail if a required feature is absent. |
| One string tensor with shape `[1]` | Rejected even though each generated request would contain one record. The declared dimension must be variable. |
| Two float tensors | Rejected. A client that supplies both tensors directly may still work. |

Request construction precedes the server retry loop. Raising the loading deadline cannot repair these errors. [Inspect the exported keys and shapes](../tensorflow-savedmodel/signatures.md) and exercise the real client interface separately if the builder cannot express it.

## Where did warmup go?

Set [`make_warmup`](https://www.tensorflow.org/tfx/guide/infra_validator#producing_a_savedmodel_with_warmup) to reuse validation requests when a serving process initializes. After all binaries pass, with requests present, the [executor copies the model](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L293-L307) into the InfraBlessing output and writes prediction logs there. To publish this copy with TFX 1.15.0's standard Pusher, pass the InfraBlessing as `infra_blessing` and omit the Trainer's `model` input. The [Pusher executor](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/pusher/executor.py#L119-L136) prefers an explicit model when both inputs are present. It requires the blessing to contain a model when used as the model source.

The copy is created after validation. If first-request latency matters, measure it on the published copy under the [target configuration](validation.md).
