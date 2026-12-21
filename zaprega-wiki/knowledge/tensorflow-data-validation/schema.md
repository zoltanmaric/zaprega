# Is the missing value an error?

Statistics describe one batch. A schema describes what future batches must satisfy. Infer a draft with `infer_schema(stats)`, review it and keep the approved version for the next batch. Relearning the rules from each incoming batch can make an error look normal.

## Which check should I use?

- For an unfamiliar batch, [profile the relevant population](statistics.md) before choosing rules.
- For a broken contract, validate against the reviewed schema. If a field is legitimately absent in serving, [scope that rule to training](#is-a-missing-label-expected). To identify individual failures, [inspect records by anomaly](#investigate-a-new-code).
- For a change in the mix of otherwise valid values, [compare two populations](comparisons.md). Choose training versus serving for skew, or successive batches for drift.

## Review what the sample implies

The [inference example](https://www.tensorflow.org/tfx/data_validation/get_started#inferring_a_schema_over_the_data) distinguishes three questions about `payment_type`.

- **How often is it present?** With `presence.min_fraction` set to 0.5, 60 of 100 records meet that threshold. Check any absolute minimum count too.
- **How many values can a present record have?** A minimum and maximum value count of one still exclude two payment codes on one ride. For required features with equal observed minimum and maximum counts, inference normally proposes a fixed shape. Use `infer_feature_shape=False` if the observed length is incidental.
- **Which values are allowed?** A string can have the right type and still fall outside the approved domain. Check that the inferred set includes valid rare cases.

## Investigate a new code

[Aggregate validation](https://www.tensorflow.org/tfx/data_validation/get_started#matching_the_statistics_of_the_dataset_against_a_schema) compares new statistics with the schema using `validate_statistics`. Its `Anomalies` report identifies `Prcard` in fewer than 1% of payment values. If the provider introduced a legitimate method, add it to the domain. If a reader truncated another code, repair the reader and regenerate the statistics.

To see what the affected rides have in common, pass `StatsOptions(schema=schema)` to [`validate_examples_in_tfrecord`](https://www.tensorflow.org/tfx/data_validation/get_started#checking_for_errors_on_a_per-example_basis). It returns statistics grouped by anomaly. A group can reveal that most affected rides came from one vendor.

For concrete records, set `num_sampled_examples` in the [TFRecord](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/utils/validation_lib.py#L67-L112) or [CSV](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/utils/validation_lib.py#L187-L236) helper. TFDV 1.15.1 returns the statistics plus up to that many records per anomaly. For a custom format or a Beam pipeline that needs to keep every offending record, use [`IdentifyAnomalousExamples`](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L707-L749) on single-row Arrow batches. Keep any source identifiers needed to locate the original rows.

## Is a missing label expected?

A taxi model learns from `tips`, but the eventual tip is unknown when predicting. Keep the label required for training. In the [environment example](https://www.tensorflow.org/tfx/data_validation/get_started#schema_environments), add `TRAINING` and `SERVING` to `schema.default_environment` and add `SERVING` to the label's `not_in_environment`. Features can also specify membership with `in_environment`.

Validate serving data with `environment='SERVING'`. The missing tip is allowed there and still fails the training requirement. A misspelled environment raises [`ValueError` in 1.15.1](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L432-L436). To check whether the mix of valid payment codes changed, [compare distributions](comparisons.md).
