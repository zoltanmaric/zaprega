# MLOps sources and review limits

Reviewed 17 December 2026. Scope covers the five linked articles, with selected implementation checks. The version tags below identify the code inspected. The guides and code have different release dates. No TensorFlow server, cloud pipeline or production load test ran.

## Google Cloud

[Continuous delivery and automation pipelines in machine learning](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning), Cloud Architecture Center, updated 9 December 2026. Reviewed the article from the development cycle through the deployment and design considerations. The linked product manuals and platform configurations were outside scope.

- **Data science steps.** Extract and examine data before splitting and transforming it. Fitting produces a model. Evaluation measures held-out performance, validation applies release criteria and monitoring can prompt a new experiment.
- **Levels 0–2.** A manual model handoff can coexist with automated service deployment. At [level 1](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_1_ml_pipeline_automation), reusable components carry experiments into production. Validation, triggers and metadata support repeated training. At [level 2](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#mlops_level_2_cicd_pipeline_automation), a separate build and delivery path updates those components. The production pipeline then trains candidates for the registry.
- **Validation and triggers.** The guide recommends stopping on schema violations and considers a distribution shift a retraining trigger. It calls for comparing the candidate with the current model across segments and checking deployment compatibility. A trigger alone supplies no labeled comparison.
- **Features and [metadata](https://docs.cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning#metadata_management).** An optional feature store serves consistent definitions. The run record includes component versions, executor, times, parameters, metrics, output references and a pointer to the previous model. These aid recovery. The guide leaves the rules for retrying side effects and reusing a result across runs to the implementation.
- **Integration, delivery and design considerations.** The article covers component tests, staged releases with manual approval, request and load checks, managed orchestration, monitoring, traffic splitting, artifact verification and access controls. Product suggestions are examples. The guide provides no universal thresholds for promotion or retraining.

## SavedModel

[Using the SavedModel format](https://www.tensorflow.org/guide/saved_model), TensorFlow, updated 5 November 2026. The disk layout distinguishes variables and graph assets from optional consumer files. The custom model and signature sections distinguish functions restored in Python from named endpoints for serving tools. The CLI examples inspect and invoke exports.

The guide advises explicit signatures for custom modules. In TensorFlow 2.16.1 the [save path](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/saved_model/save.py#L1551-L1558) can call [automatic discovery](https://github.com/tensorflow/tensorflow/blob/v2.16.1/tensorflow/python/saved_model/signature_serialization.py#L99-L136). Without a designated default, one eligible function can be selected. Several eligible functions leave the automatic choice unresolved. This is a source check of that release.

## ML Metadata

[ML Metadata](https://www.tensorflow.org/tfx/guide/mlmd), TensorFlow Extended, updated 6 September 2024. The store example creates artifact and execution types, records events and groups a run with its artifacts in an experiment. Storage backends and remote access change how records are queried. The [1.15.0 event schema](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/proto/metadata_store.proto#L238-L269) distinguishes declared inputs from input and output events. [Attribution and association](https://github.com/google/ml-metadata/blob/v1.15.0/ml_metadata/proto/metadata_store.proto#L447-L466) link objects to contexts. These records depend on what the producer writes.

## Data validation

[Get started with TensorFlow Data Validation](https://www.tensorflow.org/tfx/data_validation/get_started), updated 9 March 2023. The guide covers statistics, schema inference and review, per-example checks, environments, slices and distribution comparisons. Its categorical example compares the largest difference in category proportions. It describes Jensen–Shannon divergence for numerical or categorical features.

The note under drift repeats the skew terminology. Follow the examples. Use `skew_comparator` with `serving_statistics` for training versus serving and `drift_comparator` with `previous_statistics` for successive periods. In [1.15.1](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L235-L328) these are distinct arguments. The [implementation](https://github.com/tensorflow/data-validation/blob/v1.15.1/tensorflow_data_validation/api/validation_api.py#L428-L456) also rejects an unknown environment.

## InfraValidator

[The InfraValidator component](https://www.tensorflow.org/tfx/guide/infra_validator), TensorFlow Extended, updated 6 September 2024. The guide describes a temporary server, selected binaries and resources, request examples, timeouts, retries and optional warmup. Its Predict example requires a single serialized `tf.Example` input. Other serving contracts need their own test.

In [TFX 1.15.0](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L270-L298) the executor builds requests only with both examples and a request specification. The [validation call](https://github.com/tensorflow/tfx/blob/v1.15.0/tfx/components/infra_validator/executor.py#L373-L398) sends requests only when the list is nonempty. The component checks whether queries succeed. It does not compare predictions with expected values.
