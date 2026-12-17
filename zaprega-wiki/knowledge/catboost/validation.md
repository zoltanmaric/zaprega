# Does a time-ordered fit prevent leakage?

No. [Category order](categorical-features.md) affects feature construction inside a fit. The validation split decides which observations enter that fit. For a forecast, check when each feature and label became available as well as when the event occurred.

[Cross-validation](https://catboost.ai/docs/en/concepts/python-reference_cv) with `type="TimeSeries"` makes one more consecutive block than the fold count. With three folds, training on A predicts B, training on AB predicts C and training on ABC predicts D. The best iteration uses the mean metric across folds. Explicit `folds` take priority, so they can express gaps or unequal windows.

For example, if the final label in block A arrives after the first prediction in B, drop that row from the training indices for this fold. Fit learned transformations such as [numeric borders](quantization.md) on the eligible rows. A chronological split alone cannot recover the earlier version of a revised feature.

## Which split selects the winner?

[Grid search](https://catboost.ai/docs/en/concepts/python-reference_catboost_grid_search) and [randomized search](https://catboost.ai/docs/en/concepts/python-reference_catboost_randomized_search) default to comparing candidates on a shuffled split, then computing cross-validation statistics for the winner. To compare candidates on supplied folds, set `search_by_train_test_split=False` and pass the splits as `cv`. The default `refit=True` fits the winner on all supplied rows.

Keep the final test period outside the search, including its refit. Then check [which iteration survived](model-selection.md) and evaluate [interval coverage](uncertainty.md) on rows that played no part in selection.
