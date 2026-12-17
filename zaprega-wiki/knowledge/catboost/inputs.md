# Which columns and rows reach the model?

A [Pool](https://catboost.ai/docs/en/concepts/python-reference_pool) binds rows to labels, feature types, weights, groups, timestamps and starting predictions. Pass it directly to `fit` with its labels already attached. For a matrix, pass labels separately. See [column roles and ranking pairs](#columns) for file input.

[FeaturesData](https://catboost.ai/docs/en/concepts/python-features-data__desc) speeds up loading mostly numeric data by skipping checks. It puts numeric columns first, then categorical columns. For a wholly numeric matrix, a NumPy `float32` array offers similar speed. For numeric data see [reusing borders](quantization.md).

## Columns

A [column description](https://catboost.ai/docs/en/concepts/input-data_column-descfile) changes how CatBoost interprets a delimited file. Omit the description and column 0 is the label. Supply one and every unlisted column is numeric, so declare the label explicitly. A row containing a label, sample identifier, temperature and wind direction puts wind direction in **column 3 but feature 1**. The first two fields never enter the feature count. In [extended LibSVM](https://catboost.ai/docs/en/concepts/input-data_libsvm), sparse feature numbers start at 1 and increase within each row. The first becomes feature 0 after loading.

Keep [groups](https://catboost.ai/docs/en/concepts/input-data_values-file) contiguous. Choose either row weights or a constant weight per group. A [pair](https://catboost.ai/docs/en/concepts/input-data_pairs-description) lists the winner’s zero-based row number first, then the loser’s and optionally a weight. Reordering rows changes what those numbers mean. A [graph](https://catboost.ai/docs/en/concepts/input-data_graph-description) requires group identifiers, excludes pairs and must accompany prediction and analysis if used in training.

A [baseline file](https://catboost.ai/docs/en/concepts/input-data_baseline) supplies initial raw scores in row order, with one column per class for multiclass models. Probabilities are invalid. See [baseline arithmetic](prediction.md).

## Derived features

Keep [category identity](categorical-features.md) stable across readers. Three other input types create new numeric features.

- [Text](https://catboost.ai/docs/en/features/text-features) becomes groups of numbers. One tokenizer, three dictionaries and two [feature calculators](https://catboost.ai/docs/en/references/text-processing__feature_calcers) give six groups per text column. Bag of words flags token presence. Naive Bayes and BM25 use permutations to limit target leakage.
- [Embeddings](https://catboost.ai/docs/en/features/embeddings-features) yield projections and nearest-neighbor statistics. To split on individual coordinates, supply them separately as numeric columns.
- [Graph features](https://catboost.ai/docs/en/features/graph-aggregated-features) add the mean, minimum and maximum of each numeric feature across neighbors. See the [graph input requirements](#columns).
