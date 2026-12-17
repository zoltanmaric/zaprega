# Which model answered the request?

A [logged checkpoint](ml-tracking.md) has a URI such as `models:/<model_id>`. Registration gives it a version under a name, such as `models:/demand/7`. An alias such as `models:/demand@champion` can move. A version tag can record a review result. [Registry workflow](https://mlflow.org/docs/latest/ml/model-registry/workflow/#deploy-and-organize-models-with-aliases-and-tags)

If a worker loaded version 7 before the alias moved to 8, looking up the alias today cannot identify yesterday’s prediction. Resolve the alias once and load the numbered version. At rollout or rollback, verify what each worker loaded. Record the registry identity, active workspace if enabled, model name and loaded version with the request. Two [registry clients](https://mlflow.org/docs/latest/ml/model-registry/workflow/) or [workspaces](https://mlflow.org/docs/latest/self-hosting/workspaces/) can resolve `models:/demand/7` to different models. Use a credential-free identifier. The [local server’s `/version`](https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/#endpoints) reports the MLflow software version.

Check [`mlflow.get_registry_uri()`](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.html#mlflow.get_registry_uri) for the default Python client. For a client created with an explicit registry URI, use that destination. Without an override, [MLflow 3.18.2](sources.md#registry-destination) keeps a self-hosted HTTP tracking URI but maps `databricks://demo` to `databricks-uc://demo` for Unity Catalog.

Use a database for a new self-hosted registry. An existing [file registry](hosting.md#why-did-the-server-select-a-store-and-then-exit) can still store numbered versions with the legacy opt-in. The [migration guide](https://mlflow.org/docs/latest/ml/model-registry/workflow/#migrating-from-stages) explains how separate registered names can represent environments with different access rights.

## Why did a new feature have no effect?

For a named-column PyFunc signature, a missing required column fails validation. An extra column can disappear before prediction. If `temperature` was optional and the request sends `temprature`, inference can succeed without using it. Unknown inference parameters can also trigger a warning while the model uses a default. Check what reaches `predict` and reject unknown fields upstream when omissions matter. [Signature validation rules](https://mlflow.org/docs/latest/ml/model/signatures/#validation-rules)

## Does a successful prediction cover the batch?

Send two distinct rows and check which ones reach the model. The [semantic search tutorial](https://mlflow.org/docs/latest/ml/deep-learning/sentence-transformers/tutorials/semantic-search/semantic-search-sentence-transformers/#detailed-breakdown-of-predict-method) selects `iloc[0, 0]` from a DataFrame. It also returns the best match with a warning when every score falls below the requested minimum. In an [isolated check](sources.md), only the first query reached the encoder and a score of 0.25 passed through a requested minimum of 0.4. These are choices in the example. For a strict cutoff, test the no-match case explicitly.

## What does a local test establish?

1. Supply a representative input example when logging the [model package](ml-flavors.md). Inspect the inferred signature, including nullable columns and inference parameters.
2. Run `mlflow.models.predict` in a fresh virtual environment. The [virtual environment inherits environment variables](https://mlflow.org/docs/latest/ml/model/#validate-models-before-deployment). Limit them to those the worker will have so local credentials cannot hide a missing dependency. [Environment validation](https://mlflow.org/docs/latest/ml/model/dependencies/#validating-environment-for-prediction)
3. Start `mlflow models serve` and POST the real request to `/invocations`. For ordered tabular data, use `dataframe_split` with explicit columns. Compare returned values and shape with the offline result. Repeat on the target to catch differences in runtime and artifact access. [Request formats](https://mlflow.org/docs/latest/ml/deployment/deploy-model-locally/#accepted-input-formats)

[Sources](sources.md)
