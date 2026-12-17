# What does a prediction interval tell us?

The 0.1 and 0.9 [quantiles](quantiles.md) bound a nominal central 80% interval for one observation. To check calibration, count how often the outcome falls inside the interval on [held-out rows](validation.md). If 72 out of 100 fall inside, observed coverage is 72%. Also compare widths and count misses on each side. This calculation describes the sample. It cannot establish coverage in every subgroup or a joint distribution across future times.

## What contributes to the spread?

[RMSEWithUncertainty](https://catboost.ai/docs/en/concepts/loss-functions-regression#RMSEWithUncertainty) fits a Gaussian mean and log standard deviation. With [virtual ensembles](https://catboost.ai/docs/en/references/uncertainty), the mean predicted variance estimates data noise and the variance of predicted means estimates model uncertainty.

The [uncertainty reference](https://catboost.ai/docs/en/references/uncertainty) describes splitting one posterior-sampling model into virtual ensembles. For example, two predicted means of 8 and 12 have variance 4. If each predicts variance 9, total variance is 9 + 4 = 13. These are variances in squared units. If you request `RawFormulaVal`, convert the second output `s` to variance with `exp(2s)`. Check the [Python prediction mode](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/python-package/catboost/core.py#L6462-L6471) first. The default for this loss is `RMSEWithUncertainty`.

## Where is total variance?

For this loss, [virtual_ensembles_predict](https://catboost.ai/docs/en/concepts/python-reference_virtual_ensembles_predict#output-format) with `prediction_type="TotalUncertainty"` returns the mean, knowledge uncertainty and data uncertainty in that order. In the example the row is `[10, 4, 9]`. Add the last two entries to get 13. Ordinary regression returns only the mean and knowledge uncertainty. Classification returns data uncertainty and total uncertainty, so the same addition would double-count the data term.
