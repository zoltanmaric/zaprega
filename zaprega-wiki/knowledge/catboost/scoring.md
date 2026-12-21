# Which score are you comparing?

[CatBoostRegressor.score](https://catboost.ai/docs/en/concepts/python-reference_catboostregressor_score) reports the coefficient of determination (R²) for a single `Quantile` prediction per row. It does not report pinball loss.

With three `MultiQuantile` levels and one label per row, ten rows give 30 predictions and ten labels. The [Python implementation](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/python-package/catboost/core.py#L6444-L6453) checks the sizes before it computes R² and raises `CatBoostError`. Compare each prediction with its row’s label using [pinball loss at the matching level](quantiles.md).

## How do I compare two saved models?

Use [`compare`](https://catboost.ai/docs/en/concepts/python-reference_catboost_modelcompare) for a Jupyter chart across both models’ tree counts on the same supplied `Pool`. For values without a chart, call [`eval_metrics`](https://catboost.ai/docs/en/concepts/python-reference_catboost_eval-metrics) on each model with that pool and the same metric settings. Both methods recalculate scores from retained trees. For the values recorded as the trees were trained, use [`get_evals_result`](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_evals_result). The recorded curve may include trees removed by [best-model selection](model-selection.md). It survived saving and reloading the native model in [a CatBoost 1.2.10 check](sources.md#targeted-capability-checks).

## Which values enter the metric?

[utils.eval_metric](https://catboost.ai/docs/en/concepts/python-reference_utils_eval_metric) takes labels and raw model outputs. Its binary classification example converts a probability `p` to `log(p / (1 - p))` first. The classifier’s [threshold example](https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_probability_threshold) shows how the same probability near 0.295 yields class 0 at 0.5 and class 1 at 0.275.

For example, the log odds of 0.8 are about 1.386. Passing 0.8 as a raw score instead would imply a probability near 0.69. Check the [prediction representation](prediction.md), then match the [objective](objectives.md), row weights and aggregation across [quantile levels](quantiles.md).

[Metric settings](https://catboost.ai/docs/en/concepts/loss-functions) can change a comparison. Check whether each reported metric uses weights. The optimized objective always uses the applicable weights. Some training metrics are skipped for speed. For example, `AUC:hints=skip_train~false` requests the training area under the curve.

Read metric arrays in the order given by the [training log](https://catboost.ai/docs/en/concepts/output-data_training-log) metadata. Its durations use seconds, whereas the [time file](https://catboost.ai/docs/en/concepts/output-data_time-info) uses milliseconds.

## Custom metrics

The [custom objective, metric and callback examples](https://catboost.ai/docs/en/concepts/python-usages-examples) separate three jobs. A scalar objective returns the negatives of the first and second derivatives for each row, accounting for weights. A metric accumulates error and weight, computes the final score and declares whether larger scores are better. A callback can stop training by returning `False` after an iteration. The first call counts one completed iteration. Metrics only update when calculated, so a callback expecting fresh values every iteration needs `metric_period=1`. The examples restrict callbacks to CPU training.
