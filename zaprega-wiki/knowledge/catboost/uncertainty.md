# What does a prediction interval tell us?

The 0.1 and 0.9 [quantiles](quantiles.md) bound a nominal central 80% interval for one observation. To check calibration, count how often the outcome falls inside the interval on [held-out rows](validation.md). If 72 out of 100 fall inside, observed coverage is 72%. Also compare widths and count misses on each side. This calculation describes the sample. It cannot establish coverage in every subgroup or a joint distribution across future times.

## What contributes to the spread?

[RMSEWithUncertainty](https://catboost.ai/docs/en/concepts/loss-functions-regression#RMSEWithUncertainty) fits a Gaussian mean and log standard deviation. With [virtual ensembles](https://catboost.ai/docs/en/references/uncertainty), the mean predicted variance estimates data noise and the variance of predicted means estimates model uncertainty.

The [uncertainty reference](https://catboost.ai/docs/en/references/uncertainty) describes splitting one posterior-sampling model into virtual ensembles. For example, two predicted means of 8 and 12 have variance 4. If each predicts variance 9, total variance is 9 + 4 = 13. These are variances in squared units. The [raw model output](prediction.md) for log standard deviation must be converted to variance first. For log standard deviation `s`, the variance is `exp(2s)`.
