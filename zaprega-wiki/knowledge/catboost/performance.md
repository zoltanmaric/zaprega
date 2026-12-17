# What makes training expensive or hard to reproduce?

[GPU training](https://catboost.ai/docs/en/features/training-on-gpu) can vary between runs because floating-point sums can occur in different orders. Check device support for the [chosen loss](quantiles.md) and the [installed runtime](deployment.md).

[Bayesian bootstrap](https://catboost.ai/docs/en/concepts/algorithm-main-stages_bootstrap-options) varies row weights. Bernoulli sampling reduces the rows scored. Minimum variance sampling favors large gradients. The [speed guide](https://catboost.ai/docs/en/concepts/speed-up-training) also suggests limiting categorical combinations and reusing quantized data when inputs and borders are unchanged and there are no categorical features. [`used_ram_limit`](https://catboost.ai/docs/en/references/training-parameters/performance) targets only memory for categorical statistics and can be exceeded.

For example, a combination of two categorical features with 100 possible values each has up to 10,000 pairs. For [model size regularization](https://catboost.ai/docs/en/references/model-size-reg), the CPU counts observed combinations and the GPU counts possible ones. The same [categorical features](categorical-features.md) can therefore carry different split penalties.

## Resuming a fit

[Snapshots](https://catboost.ai/docs/en/features/snapshots) resume interrupted fits with the same parameters and directory. When enabled, the default interval is 600 seconds. [Disabling file writes](https://catboost.ai/docs/en/references/training-parameters/output) disables snapshots and visualization. Skipping [final categorical statistics](https://catboost.ai/docs/en/references/training-parameters/ctr#final_ctr_computation_mode) leaves a model unusable for prediction. Verify the [retained tree count](model-selection.md) before serving.
