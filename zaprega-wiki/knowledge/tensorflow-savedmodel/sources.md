# SavedModel sources and coverage

Read [Using the SavedModel format](https://www.tensorflow.org/guide/saved_model), TensorFlow Core, updated 5 November 2026, in full on 17 December 2026. [Export](export.md) covers Keras, serving versions, disk contents, tracked state and fine-tuning. [Signatures](signatures.md) covers tracing, explicit endpoints, C++ graph selection and the CLI. The linked notebooks, converter manuals and server tutorial are outside this review. A follow-up checked the format choices in the guide's introduction and Keras section against the 19 December 2026 edition.

## Export checks

- The guide recommends explicit signatures for custom modules. In TensorFlow 2.16.1 the [save path](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/saved_model/save.py#L1551-L1558) also calls [discovery](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/saved_model/signature_serialization.py#L99-L136) when signatures are omitted. A designated default takes precedence over counting candidates.
- The [proto-splitting section](https://www.tensorflow.org/guide/saved_model#proto-splitting) addresses the 2 GB limit on an individual protocol buffer. A directory larger than that can contain separate checkpoint files. Check which message failed to serialize before diagnosing this limit. The guide suggests `experimental_image_format=True`, but [the open-source flag](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/saved_model/save_options.py#L24) activates a [guard rejecting that option](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/saved_model/save_options.py#L204-L208) in 2.16.1.

## Fingerprint

For a standard `saved_model.pb` export, [TensorFlow 2.16.1](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/cc/saved_model/fingerprinting.cc#L152-L205) computes hashes from the model protobuf and the checkpoint index. This path does not read the bytes of a separate vocabulary file in `assets/`. The [classifier example](export.md#which-version-is-this) therefore checks that file separately.

## CLI inputs

The TensorFlow 2.16.1 [CLI caller](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/tools/saved_model_cli.py#L938-L940) uses the [parser’s default literal mode](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/tools/saved_model_cli.py#L792-L827). Python’s `ast.literal_eval` accepted `[3.0,5.0]` and rejected `np.array([3,5], dtype=np.float32)`. The [Example parser](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/tools/saved_model_cli.py#L830-L885) takes a list of dictionaries and serializes each record.

These checks cover the tagged source and literal parsing. The worked examples are illustrative. No export, CLI, C++ loader or serving process ran.

[SavedModel questions](index.md)
