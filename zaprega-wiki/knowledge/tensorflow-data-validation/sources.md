# TensorFlow Data Validation evidence

Read the English [Get started with TensorFlow Data Validation](https://www.tensorflow.org/tfx/data_validation/get_started), updated 9 March 2023, including the code through the final slicing example. The [statistics page](statistics.md) covers readers, cloud execution, connectors and slicing. [Schema checks](schema.md) cover inference, review, aggregate and per-example results and environments. [Comparisons](comparisons.md) covers both population checks.

## Static checks against TFDV 1.15.1

- [`validate_statistics`](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L235-L328) forwards previous and serving statistics separately. The [implementation](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L424-L478) checks environment names and selects a dataset independently from each statistics list. This supports the article's two different calls despite the repeated skew note.
- [Dataset selection](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L660-L700) explains why creating statistics for several slices does not validate each one. The country counts and payment proportions in these notes are worked examples.

- The tagged [TFRecord](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/utils/validation_lib.py#L127-L155) and [CSV](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/utils/validation_lib.py#L266-L294) wrappers build the article's anomaly summaries with the same Beam transform. Each can also sample records by anomaly when requested.

No TFDV or cloud jobs were run. The comparator recommendations and reported cash distance come from the article. Native distance calculations, wheel availability, linked notebooks and screenshot contents were outside the review. [Topic index](index.md)
