# Why does Python work while a client fails?

There are two separate questions. Did TensorFlow save a computation for this input? Did the exporter give the serving client a name for it?

## A scalar works but a batch fails

A `tf.function` traces Python operations into a graph for compatible inputs. The export stores these concrete functions. Imagine a scale factor of two and a single trace for a scalar `float32`. The restored method can double `3.0`. It cannot generate a new graph from Python when given a vector of two floats. The [custom model example](https://www.tensorflow.org/guide/saved_model#loading_and_using_a_custom_model) shows the matching error.

Before saving, obtain a trace for `tf.TensorSpec([None], tf.float32, name="x")` if callers send vectors of varying lengths. This describes one dimension of unknown length. A scalar has zero dimensions. To support both, export separate traces under distinct keys.

## A method works but the default endpoint disappears

A function's `input_signature` describes acceptable arguments. The `signatures` argument to `tf.saved_model.save` publishes endpoints. A single concrete function gets the key `serving_default`. A mapping can expose both `serving_default` and `batch`. Return a dictionary such as `{"doubled": 2 * x}` to give the output a stable key. Imported signatures return dictionaries. See [specifying signatures](https://www.tensorflow.org/guide/saved_model#specifying_signatures_during_export).

Without explicit signatures or a designated default, TensorFlow 2.16.1 can pick the only eligible function on the root object. Add a second eligible function and discovery returns no choice. Both restored methods might still work. Explicitly publish the keys clients use and check them after export. See the [selection logic](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/saved_model/signature_serialization.py#L99-L133).

## What should the client send?

For a trusted export, use [CLI inspection and execution](https://www.tensorflow.org/guide/saved_model#details_of_the_savedmodel_command_line_interface). First list graph variants and signatures. Then use the complete tag set for the variant, the endpoint key and the logical input key shown in its definition. A C++ loader also selects the graph by tags.

```sh
saved_model_cli show --dir model/1 --all
saved_model_cli run --dir model/1 --tag_set serve --signature_def batch \
  --input_exprs 'x=[3.0,5.0]'
```

This example assumes the `batch` endpoint above. TensorFlow 2.16.1 [parses the input as a Python literal](sources.md#cli-inputs). A call to `np.array(...)` fails before the model runs. Expect `doubled` values of 6 and 10. A successful call under `batch` says nothing about a client still using `serving_default`.

Use `--inputs` for saved arrays, `--input_examples` for a list of feature dictionaries that the CLI serializes as Example records and `--outdir` to retain arrays by output key. For remote calls, check [which requests InfraValidator can build](../tfx-infravalidator/requests.md).
