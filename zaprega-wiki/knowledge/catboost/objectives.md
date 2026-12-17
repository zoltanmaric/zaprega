# Which loss matches the target?

[`loss_function`](https://catboost.ai/docs/en/references/training-parameters/common) drives fitting. `eval_metric` controls model selection and overfitting detection. `custom_metric` adds diagnostics. Passing two aliases for one parameter raises an error.

| What does one row describe? | What changes in the loss? |
| --- | --- |
| One number | [Regression](https://catboost.ai/docs/en/concepts/loss-functions-regression) includes squared error, absolute error and asymmetric squared error (`Expectile`). CatBoost divides absolute percentage error by at least one. Tweedie requires nonnegative labels. Survival objectives encode censoring separately through signed times or intervals. |
| Several measured outcomes | [MultiRMSE](https://catboost.ai/docs/en/concepts/loss-functions-multiregression) sums squared errors across target dimensions. Its missing-label variant normalizes each dimension by the weight observed for that dimension. |
| One class or several labels | [Binary classification](https://catboost.ai/docs/en/concepts/loss-functions-classification) distinguishes hard labels from probabilities. [MultiClass](https://catboost.ai/docs/en/concepts/loss-functions-multiclassification) scores one class among alternatives. [Multilabel](https://catboost.ai/docs/en/concepts/loss-functions-multilabel-classification) scores each label separately. Classic accuracy requires the whole label vector to match. |
| Items ordered within groups | [PairLogit](https://catboost.ai/docs/en/concepts/loss-functions-ranking) weights winner–loser pairs. CatBoost can derive them from relevance labels within groups. [QueryAverage](https://catboost.ai/docs/en/references/queryaverage) averages the labels of the highest-scored items. [Normalized discounted cumulative gain](https://catboost.ai/docs/en/references/ndcg) also rewards placing relevant items earlier. |

Use [MultiQuantile](quantiles.md) for several probability levels of one target. Use [uncertainty estimates](uncertainty.md) to examine the spread of a predictive distribution. With [ranking pairs](inputs.md#columns), row order matters because pair indices identify rows.

Check [how scores are computed](scoring.md) before using a reported metric for [model selection](model-selection.md).
