# Which numerical splits can a tree try?

[Quantization](https://catboost.ai/docs/en/concepts/quantization) divides numerical values into bins, limiting the thresholds a tree can try. With two bins, `Uniform` divides the observed range in half while `Median` aims to put half the rows on each side. For values 1, 2, 3 and 100 the first rule isolates 100. The second separates 1 and 2 from 3 and 100. The [tree builder](boosting.md) scores splits among the available candidates.

## Missing values

[Missing numerical values](https://catboost.ai/docs/en/concepts/algorithm-missing-values-processing) sort below observed values by default. `Max` puts them above. Both modes consider a split isolating them. `Forbidden` raises an error. Per-feature settings override the global mode. [Categorical values](categorical-features.md) have a separate representation.

## Reusing borders

For [pre-quantized data](https://catboost.ai/docs/en/concepts/python-reference_save_quantization_borders), the example saves the training split points with `train.save_quantization_borders("borders.dat")` and applies them with `validation.quantize(input_borders="borders.dat")`.

For repeated fits on the same data, the [speed guide](https://catboost.ai/docs/en/concepts/speed-up-training#reusing-quantized-datasets) recommends saving the quantized `Pool` and reopening it with `quantized://`. Use it when the data has no categorical features and the rows and quantization settings stay fixed. For new rows, apply the saved borders instead. Keep fold-specific borders and data separate when the training rows change.

[Border files](https://catboost.ai/docs/en/concepts/input-data_custom-borders) store one numeric split per line. A feature can override the global missing-value rule, but all its borders must agree. [Export](https://catboost.ai/docs/en/concepts/output-data_custom-borders) can omit the rule when training saw no missing values. Keep the [validation split](validation.md) fixed when comparing border choices.
