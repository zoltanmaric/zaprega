# Tracking training runs and models

## What should identify a result?

Use a run to compare executions. For a sweep, decide whether you need [every candidate as a run or just its scores](#which-trial-should-i-repeat). For several checkpoints from one fit, [compare logged model IDs on the same validation data](#which-checkpoint-should-i-register). For deployment, record the [registry version the worker loaded](ml-serving.md) because an alias can move.

One training run can produce many checkpoints. MLflow 3 gives each logged model its own ID and stores its files under the experiment. Listing the run’s artifacts can therefore miss the model. Keep the URI returned by `log_model(name=...)`. [Migration guide](https://mlflow.org/docs/latest/ml/mlflow-3/#model-artifacts-storage-location)

## What can I capture from an existing fit?

The [tracking quickstart](https://mlflow.org/docs/latest/ml/tracking/quickstart/#step-3---train-a-model-with-mlflow-autologging) starts with framework-specific autologging before the fit. Use the [integration’s capture list](https://mlflow.org/docs/latest/ml/tracking/autolog/#supported-libraries) to check which fit API, metrics and artifacts it covers. `mlflow.autolog()` enables supported integrations together. A framework-specific call takes precedence, including defaults for its omitted arguments. [MLflow 3.18.2 configuration](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/tracking/fluent.py#L3621-L3671)

- Use `set_experiment` to group related runs. For supported fits, autologging can create and close a run. Open `start_run()` yourself when you need to attach custom metrics or input revisions to that fit. With `exclusive=True`, a user-created active run makes supported patches skip automatic capture. [Run setup](https://mlflow.org/docs/latest/ml/tracking/quickstart/#step-1---set-up-mlflow) · [Autologging bypass in 3.18.2](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/utils/autologging_utils/safety.py#L375-L404)
- For scikit-learn fits, `mlflow.sklearn.autolog()` captures estimator parameters, training scores and the fitted model. Log the validation metric explicitly when its calculation or dataset association matters. [scikit-learn API](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.sklearn.html#mlflow.sklearn.autolog)
- `mlflow.pytorch.autolog()` hooks Lightning’s `Trainer.fit`. For a custom PyTorch loop, call `log_metrics(..., step=epoch)` and the flavor’s `log_model` explicitly. The PyTorch guide’s introductory example incorrectly claims automatic capture for a native loop. Its manual logging section agrees with the hooks in 3.18.2. [Manual logging](https://mlflow.org/docs/latest/ml/deep-learning/pytorch/#manual-logging) · [Fit hooks](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/pytorch/__init__.py#L1484-L1504)
- For a direct CatBoost fit, log parameters and scores explicitly and use `mlflow.catboost.log_model` to package the model. The [CatBoost flavor](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.catboost.html#mlflow.catboost.log_model) handles model packaging. The [3.18.2 automatic integration map](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/tracking/fluent.py#L3760-L3806) has no CatBoost fit integration.

## Which trial should I repeat?

For `GridSearchCV` or `RandomizedSearchCV`, scikit-learn autologging records the search in a parent run and creates child runs for the best five parameter sets by default. Use the parent’s `cv_results.csv` for the whole search or set `max_tuning_runs=None` when every candidate needs a child run. For multiple scorers, the limit follows the first scorer’s rank column, which can differ from the refit criterion. [scikit-learn API](https://mlflow.org/docs/latest/api_reference/python_api/mlflow.sklearn.html#mlflow.sklearn.autolog) · [3.18.2 check](sources.md#fit-capture-and-trial-coverage)

For a custom sweep, open a parent run and start each trial inside it with `start_run(nested=True)`. Put each trial’s parameters, metrics and diagnostic plots on its child. Search runs by `tags.mlflow.parentRunId`. Quote parameter values even for numbers, as in `params.depth = '6' AND metrics.rmse < 2`. [Child runs](https://mlflow.org/docs/latest/ml/traditional-ml/tutorials/hyperparameter-tuning/part1-child-runs/) · [Run filters](https://mlflow.org/docs/latest/ml/search/search-runs/#2---searching-by-params)

For a repeatable training command, an [MLflow Project](https://mlflow.org/docs/latest/ml/projects/#project-components) describes entry points, inputs and environment. Record the code revision and exact input versions alongside the trial.

**Searching by tag?** The [search guide](https://mlflow.org/docs/latest/ml/search/search-models/#key-differences-from-search_runs) rules out tag filters, but the [tracking example](https://mlflow.org/docs/latest/ml/tracking/tracking-api/#searching-and-querying-logged-models) uses them. In [3.18.2’s SQL store](sources.md), `search_logged_models` checks tags on the logged model. A tag on its parent run alone will not match.

## What resources did the fit use?

Use built-in system metrics for CPU, memory, disk, network and supported GPUs. `start_run(log_system_metrics=True)` enables them for one run and overrides the global setting. Install `psutil` and the GPU backend if needed. The default sampling interval is ten seconds. A run can end before the monitor publishes its first sample. For short runs, shorten the interval and check the recorded history. [System metrics guide](https://mlflow.org/docs/latest/ml/tracking/system-metrics/) · [3.18.2 monitor loop](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/system_metrics/system_metrics_monitor.py#L119-L146)

## Can I recover the same rows?

Log each input with its role, such as `mlflow.log_input(validation, context="validation")`. Keep an immutable source revision and the split rule. A metadata-only dataset never hashes the rows. Even a content-based digest can miss a correction. [Dataset tracking](https://mlflow.org/docs/latest/ml/dataset/#best-practices) · [Kedro input tracking](../kedro/development.md)

**Checked example.** MLflow [3.18.0’s pandas digest](https://github.com/mlflow/mlflow/blob/v3.18.0/mlflow/data/digest_utils.py#L7-L46) hashes selected columns from the first 10,000 rows, the row count and column names. Running the isolated functions with pandas 3.1.2 on `DataFrame({"x": range(10001)})` gave `428715bf`. Changing the last value to −1 kept that digest. Changing the preceding value to −1 as well gave `0389ed08`. A matching digest alone cannot establish that two trials saw identical data.

## Which checkpoint should I register?

Suppose epoch 8 beats epoch 12 on validation but loses on training. Log each score with the checkpoint’s `model_id`, the corresponding `dataset` and epoch as `step`. In `search_logged_models`, scope the metric filter **and sort order** to the validation name and digest. Sort RMSE ascending. Check the source revision before taking the winner. [Metric links](https://mlflow.org/docs/latest/ml/tracking/#linking-metrics-to-models-and-datasets) · [Dataset-specific ordering](https://mlflow.org/docs/latest/ml/search/search-models/#advanced-ordering)

Ranking still returns a winner when every model is poor. Use `mlflow.models.evaluate` to compute classic ML metrics, then `mlflow.validate_evaluation_results` to check release thresholds. GenAI scorers use a separate API. [Evaluation and validation](https://mlflow.org/docs/latest/ml/evaluation/#model-validation) · [Package the winner](ml-flavors.md) · [Sources](sources.md)

## Can I score predictions after the labels arrive?

Join outcomes to the original predictions by request ID. Pass the aligned columns as `targets` and `predictions` to `mlflow.data.from_pandas`. Then call [`mlflow.models.evaluate`](https://mlflow.org/docs/latest/ml/dataset/#integration-with-mlflow-evaluate) on that dataset without supplying a model. Rerunning the current alias instead would score a potentially different deployment.

## Which run should I compare?

A scheduler’s successful retry answers whether a task completed. To compare
two configurations, choose the same evaluation inputs and metric definition.
Record their revisions alongside the settings, score and output reference
in [MLflow Tracking](https://mlflow.org/docs/latest/tracking/index.html).
When another system launches the work, keep its execution identifier as a
tag. A Metaflow resume creates a new run and may reuse earlier tasks.
Decide whether the comparison needs a new measurement before counting that
resume as another trial.

The [Kedro integration](../kedro/development.md#tracking-experiments-and-serving-results)
can log parameters and saved artifacts. Identify unchanged input versions
explicitly. A link to an artifact alone does not establish which input
produced it. See [the Kedro and Metaflow integration study](../../investigations/kedro-metaflow-integration.md)
for when to introduce a separate experiment history.
