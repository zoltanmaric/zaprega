# What moved this prediction?

| Question | Read the result this way |
| --- | --- |
| Which features move predictions? | [PredictionValuesChange](https://catboost.ai/docs/en/concepts/fstr) distributes 100 points across features. The ranking default, `LossFunctionChange`, approximates feature removal using the existing trees. It depends on the evaluation data and can be negative. |
| Why this prediction? | [Shapley additive explanations](https://catboost.ai/docs/en/concepts/shap-values) return feature contributions plus a final expected value. Sum all entries to recover the raw prediction. |
| Does one feature change the effect of another? | [Interaction strength](https://catboost.ai/docs/en/concepts/feature-interaction) compares leaf values when two splits agree or differ. Internal scores can treat a combination as a feature. |
| Why do two curves disagree? | [Feature charts](https://catboost.ai/docs/en/concepts/feature-analysis-graph) show the mean prediction for rows actually in each bin and the mean after moving **all** rows into that bin. The populations differ. |
| Which training examples matter? | [Object importance](https://catboost.ai/docs/en/concepts/ostr) estimates each training row’s effect on the optimized metric per evaluation row or averaged across rows. |

For example, an expected value of 10 and contributions of +3 and −1 yield a [raw score](scoring.md) of 12. For binary classification, apply the probability transformation to the sum. Transforming each contribution first breaks the equality.

In the [object influence matrix](https://catboost.ai/docs/en/concepts/output-data_ostr), validation rows cross training columns. A positive entry raises the metric, which is worse for a loss. Check [row identity](inputs.md#columns) before attributing an effect to a record. A model explanation alone cannot establish cause and effect.
