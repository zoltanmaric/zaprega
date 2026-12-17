# Why were fewer trees saved than trained?

[Early stopping](https://catboost.ai/docs/en/references/training-parameters/overfitting-detection) limits training. `early_stopping_rounds` selects `Iter`, which counts rounds since the best score. Only `IncToDec` uses `od_pval`. Separately, [`use_best_model`](https://catboost.ai/docs/en/references/training-parameters/common#use_best_model) retains trees through the best validation iteration, subject to `best_model_min_trees`.

For example, suppose the best validation score occurs at zero-based iteration 19. With ten rounds of patience and no improvement, training can continue through iteration 29. With best-model selection enabled and no higher minimum, the saved model contains 20 trees. Compare the [prediction prefix](prediction.md) ending at 20.

[Fit](https://catboost.ai/docs/en/concepts/python-reference_catboost_fit) arguments override matching constructor settings. The last validation set determines [best_iteration_](https://catboost.ai/docs/en/concepts/python-reference_catboost_attributes). Check `tree_count_` for the retained count and [get_all_params()](https://catboost.ai/docs/en/concepts/python-reference_catboost_get_all_params) for effective settings, including defaults calculated during training. `get_params()` only reports explicit settings.

## What should change on the next fit?

Check the [validation split](validation.md) and [selection metric](objectives.md) first. The [tuning guide](https://catboost.ai/docs/en/concepts/parameter-tuning) starts with the validation curve. If it still improves at the tree limit, try a higher learning rate. If it deteriorates early, try a lower one. Then assess depth and leaf regularization. The [parameter reference](https://catboost.ai/docs/en/references/training-parameters/common#learning_rate) qualifies the guide's automatic rate advice. It lists automatic selection for `Logloss`, `MultiClass` and `RMSE` when leaf estimation method, iteration count for leaf estimation and `l2_leaf_reg` are all unset. For other cases it lists 0.03.

For a learning curve, [Jupyter](https://catboost.ai/docs/en/features/visualization_jupyter-notebook) can plot during fitting or read logs afterward. `MetricVisualizer(path, subdirs=True)` reads child directories and skips logs directly under `path`. [TensorBoard](https://catboost.ai/docs/en/features/visualization_tensorboard) reads the training directory.
