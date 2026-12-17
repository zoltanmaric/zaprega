# How do I reproduce a prediction?

[Prediction](https://catboost.ai/docs/en/concepts/python-reference_catboost_predict) requires all used features in training order unless both sides supply names for matching. Tree indices start at zero and the upper bound is exclusive. For example, `ntree_end=20` with the default start uses trees 0 through 19. Zero as the end means all remaining trees. [Staged prediction](https://catboost.ai/docs/en/concepts/python-reference_catboost_staged_predict) yields growing prefixes. [Shrinking](https://catboost.ai/docs/en/concepts/python-reference_catboost_shrink) changes the model and resets its bias to zero if the retained range starts after tree 0.

To reproduce the [best iteration](model-selection.md), check the saved tree count and [input columns](inputs.md#columns). For classification, compare [raw scores](scoring.md) before checking the class threshold. To check a [feature explanation](explanations.md), compare its sum with the raw prediction for the same row and tree range. For Gaussian regression, the [uncertainty objective](uncertainty.md) returns a mean and log standard deviation when you explicitly request `RawFormulaVal`.

## Baselines and model sums

The [baseline example](https://catboost.ai/docs/en/concepts/python-usages-examples) fits a linear model first. CatBoost learns a correction from its raw predictions. Predicting on a pool containing that baseline already includes it. With a plain matrix, add the linear prediction once. [sum_models](https://catboost.ai/docs/en/concepts/python-reference_sum_models) adds model contributions with unit weights by default. An equal average of four models needs four weights of 0.25.

For a baseline of 10 and correction of 2 the answer is 12. Getting 2 suggests the baseline was omitted and 22 suggests it was applied twice. Include such a case in an [export check](deployment.md).
