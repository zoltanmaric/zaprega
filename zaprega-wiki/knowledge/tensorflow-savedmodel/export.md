# What must travel with the model?

Suppose a classifier maps a word to a row number in a vocabulary table, then reads a learned weight at that row. The same row can mean different words in two releases. Copy the complete export directory as one version.

| File or directory | What the classifier needs it for |
| --- | --- |
| `saved_model.pb` | Describes the computation and the named operations a client can call. |
| `variables/` | Holds the checkpoint with the learned weights. |
| `assets/` | Carries files the graph reads, such as the vocabulary used to initialize the table. |
| `assets.extra/` | Can carry files for another consumer, such as display labels. TensorFlow's graph loader ignores them. |
| `fingerprint.pb` | Records hashes of selected model components. TensorFlow describes its fingerprint reader as experimental. |

Omitting the vocabulary can break table initialization. Omitting the display labels can leave inference working while a user interface cannot explain the result. Exercise both consumers. The [disk layout](https://www.tensorflow.org/guide/saved_model#the_savedmodel_format_on_disk) explains why each needs a different check.

## Which version is this?

In the guide's [image classifier](https://www.tensorflow.org/guide/saved_model#creating_a_savedmodel_from_keras), the final directory name `1/` identifies a version to TensorFlow Serving. Suppose two words trade places in the vocabulary file while the graph and weights stay fixed. A word can now select a different weight even though the directory and [SavedModel fingerprint](sources.md#fingerprint) still match.

Record the vocabulary’s SHA-256 digest with the approved release and compare it with the file the reader loads. A prediction on a word whose row changed can then show the effect on the classifier.

Treat exports as executable code. For Keras, the guide flags its introductory workflow as deprecated and points to `.keras` for saving a Keras model and `Model.export` for inference. Its low-level examples use `tf.saved_model.save`.

## Can I keep training it?

For a custom `tf.Module`, saving follows tracked submodules, variables and traced TensorFlow functions. A Python helper that constructs a vocabulary at training time does not travel as Python source. A restored call can use the resulting table if the export captured its dependencies. See [saving a custom model](https://www.tensorflow.org/guide/saved_model#saving_a_custom_model).

In a simple case, take gradients through a restored function and update its exposed variable. For a network with dropout, first check whether the export includes a training call as well as inference. Check the intended trainable subset, frozen weights and any regularization losses. Updating every variable or always using inference behavior changes the training procedure. See [general fine-tuning](https://www.tensorflow.org/guide/saved_model#general_fine-tuning).

Next, [inspect the actual callable interface](signatures.md).
