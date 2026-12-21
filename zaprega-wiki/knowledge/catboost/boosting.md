# How does CatBoost grow a tree?

[Training](https://catboost.ai/docs/en/concepts/algorithm-main-stages) builds a sequence of corrections. The [objective](objectives.md) defines the error. For squared error, the negative gradient points along the residual. If a target is 12 and the prediction is 8, the next tree should push that prediction up. Rows sharing a leaf receive the same correction.

Each new tree approximates the negative gradient of the loss. [Split scores](https://catboost.ai/docs/en/concepts/algorithm-score-functions) measure how well a candidate does this. [Numeric borders](quantization.md) limit the candidate thresholds. [Sampling](performance.md) changes which rows or weights contribute to the comparison.

The [boosting_type parameter](https://catboost.ai/docs/en/references/training-parameters/common#boosting_type) selects classic `Plain` or `Ordered` boosting. The manual describes a possible quality gain on small datasets at a speed cost for Ordered. Separately, [category statistics](categorical-features.md) depend on row order.

## Can I require a direction or discourage an expensive input?

For CPU training, [`monotone_constraints`](https://catboost.ai/docs/en/references/training-parameters/common#monotone_constraints) can require predictions to stay level or rise (`1`), or stay level or fall (`-1`), as one numerical feature increases and other inputs stay fixed. CatBoost 1.2.10 rejected these constraints with the `Depthwise` growth policy ([runtime check](sources.md#targeted-capability-checks)). To discourage use of a costly input, apply [feature penalties](https://catboost.ai/docs/en/concepts/algorithm-score-functions#per-object-feature-penalties). `first_feature_use_penalties` charges for adding a feature to the model. `per_object_feature_penalties` charges for the rows that use it for the first time, which fits costs incurred per prediction. Either penalty can still leave the feature in the model.

## Why does tree shape matter?

The default [symmetric tree](https://catboost.ai/docs/en/references/training-parameters/common#grow_policy) applies one split across a level, giving up to 64 leaves at depth six. `Depthwise` selects separate splits per leaf. `Lossguide` splits the leaf with the largest improvement. Both alternatives restrict export to CBM and JSON and rule out `PredictionDiff`.

With a symmetric tree, each level contributes one yes-or-no decision to the leaf index. The [tuning guide](https://catboost.ai/docs/en/concepts/parameter-tuning) reports faster prediction for symmetric trees. Check [serving and export requirements](deployment.md) before comparing growth policies on validation loss alone.
