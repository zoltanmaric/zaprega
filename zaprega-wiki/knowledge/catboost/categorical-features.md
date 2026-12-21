# Why can validation loss beat training loss?

A training row sees only the rows before it in a permutation when CatBoost computes a target statistic for its category. A validation row can use **all training rows** in that category. More observations can make that feature more informative. Even rescoring the training rows after fitting can beat the original training log. [CatBoost FAQ](https://catboost.ai/docs/en/concepts/faq)

## Which labels enter the calculation?

CatBoost can represent a category or combination by a smoothed statistic. For example, the [Borders calculation](https://catboost.ai/docs/en/concepts/algorithm-main-stages_cat-to-numberic) counts earlier rows in the same category whose target exceeded a threshold, adds a prior and divides by the earlier category count plus one. With two earlier matches, one above the threshold and a prior of 0.5, the value is 1.5 / 3 = 0.5. Categories handled by built-in one-hot encoding skip these statistics.

Suppose the next row in the same category has a target above the threshold. Its own feature is still 0.5. A subsequent row now sees two successes in three observations, giving 2.5 / 4 = 0.625. Including the third row’s label in its own feature would leak the answer.

Earlier means earlier **in a permutation** by default. [`has_time=True`](https://catboost.ai/docs/en/references/training-parameters/common#has_time) preserves input order for categorical conversion and tree selection. A `Timestamp` column determines the order when provided. Check the [validation cutoff](validation.md) separately from the [boosting algorithm](boosting.md).

The [Counter statistic](https://catboost.ai/docs/en/references/training-parameters/ctr#counter_calc_method) uses frequencies alone. Its default `SkipTest` excludes validation rows, while `Full` includes their category counts.

## Should I encode categories before fitting?

Declare category columns with [`cat_features`](https://catboost.ai/docs/en/concepts/python-reference_pool#cat_features) and pass their values directly. The [categorical feature guide](https://catboost.ai/docs/en/features/categorical-features) advises against one-hot preprocessing because it can affect speed and quality. CatBoost’s `one_hot_max_size` controls when it uses its own one-hot splits instead of category statistics. The threshold is inclusive and normally 2. Ranking defaults to 10, and CPU pairwise scoring losses such as `YetiRankPairwise` do not support one-hot encoding. Check [export constraints](deployment.md) before changing it.

Category identity depends on a [stable string representation](https://catboost.ai/docs/en/concepts/faq) across training and prediction. Strings `1` and `1.0` hash differently. For pandas users, the [speed guide](https://catboost.ai/docs/en/concepts/speed-up-training#pandas-instead-of-objects) recommends the `category` dtype to reduce preprocessing time compared with `object`.
