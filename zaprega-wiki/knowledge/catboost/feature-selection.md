# Which features can I drop?

[Feature importance](explanations.md) describes the fitted model. To ask how a smaller model performs, [select_features](https://catboost.ai/docs/en/concepts/python-reference_catboost_select_features) trains successive models and removes features. Keep the final test rows outside this process. Otherwise their labels can influence which inputs survive.

For example, to keep two of six candidates, set `features_for_select="0-5"` and `num_features_to_select=2`. These are [feature indices](inputs.md#columns). The result identifies the selected and eliminated features. Save their names when available so another reader can check the [prediction inputs](prediction.md).

## Which elimination method?

The manual recommends `RecursiveByLossFunctionChange` as a speed and accuracy compromise. It describes `RecursiveByShapValues` as the most accurate and `RecursiveByPredictionValuesChange` as the fastest, with a warning against the latter for ranking. Compare the smaller model with the full one on the same [validation folds](validation.md), repeating selection inside each training fold.

## Does selection fit the final model?

The manual’s [call example](https://catboost.ai/docs/en/concepts/python-reference_catboost_select_features#call-format) shows `train_final_model=False`, while the parameter description and [Python signature](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/python-package/catboost/core.py#L4747-L4750) default to `True`. Set it explicitly. Use `False` for the selection report alone. With `True`, use an unfitted estimator. The [implementation](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/python-package/catboost/core.py#L4858-L4859) rejects an already fitted one.
