# Which model answered the request?

A [logged checkpoint](ml-tracking.md) has a URI such as `models:/<model_id>`. Registration gives it a version under a name, such as `models:/demand/7`. An alias such as `models:/demand@champion` can move. A version tag can record a review result. [Registry workflow](https://mlflow.org/docs/latest/ml/model-registry/workflow/#deploy-and-organize-models-with-aliases-and-tags)

If a worker loaded version 7 before the alias moved to 8, looking up the alias today cannot identify yesterday’s prediction. Resolve the alias, load the numbered version and record that version with the request. Verify which version each worker loaded after a rollout or rollback. The [migration guide](https://mlflow.org/docs/latest/ml/model-registry/workflow/#migrating-from-stages) explains how separate registered names can represent environments with different access rights.

## Why did a new feature have no effect?

For a named-column PyFunc signature, a missing required column fails validation. An extra column can disappear before prediction. If `temperature` was optional and the request sends `temprature`, inference can succeed without using it. Unknown inference parameters can also trigger a warning while the model uses a default. Check what reaches `predict` and reject unknown fields upstream when omissions matter. [Signature validation rules](https://mlflow.org/docs/latest/ml/model/signatures/#validation-rules)

## What does a local test establish?

1. Supply a representative input example when logging the [model package](ml-flavors.md). Inspect the inferred signature, including nullable columns and inference parameters.
2. Run `mlflow.models.predict` in a fresh virtual environment. This tests the saved dependencies and offline inference. [Environment validation](https://mlflow.org/docs/latest/ml/model/dependencies/#validating-environment-for-prediction)
3. Start `mlflow models serve` and POST the real request to `/invocations`. For ordered tabular data, use `dataframe_split` with explicit columns. Compare returned values and shape with the offline result. Repeat on the target to catch differences in runtime and artifact access. [Request formats](https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/#accepted-input-formats)

[Sources](sources.md)
