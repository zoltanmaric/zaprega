# How do I profile a new source?

Start with a population and a date. Keep the statistics for each population separate so that a later [comparison](comparisons.md) has a clear baseline.

## Choose a reader

For `tf.train.Example` records in TFRecord files, `generate_statistics_from_tfrecord` produces a `DatasetFeatureStatisticsList`, a protocol buffer containing dataset summaries. CSV and pandas DataFrame helpers cover other common inputs. Inspect feature distributions with `visualize_statistics`. For text or images, `StatsOptions(enable_semantic_domain_stats=True)` requests extra domain statistics. [Descriptive statistics](https://www.tensorflow.org/tfx/data_validation/get_started#computing_descriptive_data_statistics)

A custom format needs a decoder. The [Beam example](https://www.tensorflow.org/tfx/data_validation/get_started#writing_custom_data_connector) uses `TFExampleRecord` as a model for that boundary. Supply a Beam collection of Arrow `RecordBatch` objects to `GenerateStatistics`. The output collection holds one statistics list. A pipeline can write that result to TFRecord for later validation.

For [Dataflow](https://www.tensorflow.org/tfx/data_validation/get_started#running_on_google_cloud), the article stages a TFDV wheel for workers, selects `DataflowRunner` and supplies project, job, staging and temporary locations. Give the statistics helper an explicit `output_path` on cloud storage. This is where the result will be written, separate from worker staging.

## Can one country fail while the batch passes?

Suppose a feature must appear in 95% of records. All 980 records from country A contain it and all 20 from B lack it. Presence is 98% overall and 0% in B.

Use `get_feature_value_slicer(features={'country': None})` in `StatsOptions.slice_functions` to create a named summary per country. Add state to the same mapping for country-state pairs, or supply a list of selected values to restrict a feature. A custom slicer yields keys paired with Arrow batches. The overall summary is included by default. [Slicing examples](https://www.tensorflow.org/tfx/data_validation/get_started#computing_statistics_over_slices_of_data)

**One call can still pass.** In [TFDV 1.15.1](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L660-L700), validation selects the sole dataset in a list or looks for the default slice among several. Multiple entries without that default raise an error. For a country-level requirement, validate each country in a separate single-entry list and retain its key with the result. To profile rows sharing a specific error instead, use [per-example checks](schema.md).
