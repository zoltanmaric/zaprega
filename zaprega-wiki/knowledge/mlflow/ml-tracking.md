# Which checkpoint earned this score?

A run records an execution. One training run can produce many checkpoints. MLflow 3 gives each logged model its own ID and stores its files under the experiment. Listing the run’s artifacts can therefore miss the model. Keep the URI returned by `log_model(name=...)`. [Migration guide](https://mlflow.org/docs/latest/ml/mlflow-3/#model-artifacts-storage-location)

## Which trial should I repeat?

Group trials under a parent run with `start_run(nested=True)`. Put each trial’s parameters, metrics and diagnostic plots on its child. Search runs by `tags.mlflow.parentRunId`. Quote parameter values even for numbers, as in `params.depth = '6' AND metrics.rmse < 2`. [Child runs](https://mlflow.org/docs/latest/ml/traditional-ml/tutorials/hyperparameter-tuning/part1-child-runs/) · [Run filters](https://mlflow.org/docs/latest/ml/search/search-runs/#2---searching-by-params)

For a repeatable training command, an [MLflow Project](https://mlflow.org/docs/latest/ml/projects/#project-components) describes entry points, inputs and environment. Record the code revision and exact input versions alongside the trial. Check the [autologging integration](https://mlflow.org/docs/latest/ml/tracking/autolog/#autolog-pytorch) for the training API in use. For example, the [PyTorch guide](https://mlflow.org/docs/latest/ml/deep-learning/pytorch/) distinguishes Lightning training from a custom loop that needs explicit logging.

**Searching by tag?** The [search guide](https://mlflow.org/docs/latest/ml/search/search-models/#key-differences-from-search_runs) rules out tag filters, but the [tracking example](https://mlflow.org/docs/latest/ml/tracking/tracking-api/#searching-and-querying-logged-models) uses them. In [3.18.2’s SQL store](sources.md), `search_logged_models` checks tags on the logged model. A tag on its parent run alone will not match.

## Can I recover the same rows?

Log each input with its role, such as `mlflow.log_input(validation, context="validation")`. Keep an immutable source revision and the split rule. A metadata-only dataset never hashes the rows. Even a content-based digest can miss a correction. [Dataset tracking](https://mlflow.org/docs/latest/ml/dataset/#best-practices) · [Kedro input tracking](../kedro/development.md)

**Checked example.** MLflow [3.18.0’s pandas digest](https://github.com/mlflow/mlflow/blob/v3.18.0/mlflow/data/digest_utils.py#L7-L46) hashes selected columns from the first 10,000 rows, the row count and column names. Running the isolated functions with pandas 3.1.2 on `DataFrame({"x": range(10001)})` gave `428715bf`. Changing the last value to −1 kept that digest. Changing the preceding value to −1 as well gave `0389ed08`. A matching digest alone cannot establish that two trials saw identical data.

## Which checkpoint should I register?

Suppose epoch 8 beats epoch 12 on validation but loses on training. Log each score with the checkpoint’s `model_id`, the corresponding `dataset` and epoch as `step`. In `search_logged_models`, scope the metric filter **and sort order** to the validation name and digest. Sort RMSE ascending. Check the source revision before taking the winner. [Metric links](https://mlflow.org/docs/latest/ml/tracking/#linking-metrics-to-models-and-datasets) · [Dataset-specific ordering](https://mlflow.org/docs/latest/ml/search/search-models/#advanced-ordering)

Ranking still returns a winner when every model is poor. Use `mlflow.models.evaluate` to compute classic ML metrics, then `mlflow.validate_evaluation_results` to check release thresholds. GenAI scorers use a separate API. [Evaluation and validation](https://mlflow.org/docs/latest/ml/evaluation/#model-validation) · [Package the winner](ml-flavors.md) · [Sources](sources.md)

## Can I score predictions after the labels arrive?

Join outcomes to the original predictions by request ID. Pass the aligned columns as `targets` and `predictions` to `mlflow.data.from_pandas`. Then call [`mlflow.models.evaluate`](https://mlflow.org/docs/latest/ml/dataset/#integration-with-mlflow-evaluate) on that dataset without supplying a model. Rerunning the current alias instead would score a potentially different deployment.
