# What makes training expensive or hard to reproduce?

[GPU training](https://catboost.ai/docs/en/features/training-on-gpu) can vary between runs because floating-point sums can occur in different orders. Check device support for the [chosen loss](quantiles.md) and the [installed runtime](deployment.md).

[Bayesian bootstrap](https://catboost.ai/docs/en/concepts/algorithm-main-stages_bootstrap-options) varies row weights. Bernoulli sampling reduces the rows scored. Minimum variance sampling favors large gradients. The [speed guide](https://catboost.ai/docs/en/concepts/speed-up-training) also suggests limiting categorical combinations and [reusing quantized data](quantization.md#reusing-borders). [`used_ram_limit`](https://catboost.ai/docs/en/references/training-parameters/performance) targets only memory for categorical statistics and can be exceeded.

For example, a combination of two categorical features with 100 possible values each has up to 10,000 pairs. For [model size regularization](https://catboost.ai/docs/en/references/model-size-reg), the CPU counts observed combinations and the GPU counts possible ones. The same [categorical features](categorical-features.md) can therefore carry different split penalties.

## Resuming a fit

Use [snapshots](https://catboost.ai/docs/en/features/snapshots) to resume an interrupted fit from its saved progress. Enable `save_snapshot` before training, then rerun in the same directory with the same parameters. The default interval when enabled is 600 seconds. [Disabling file writes](https://catboost.ai/docs/en/references/training-parameters/output) disables snapshots and visualization. The [`fit` reference](https://catboost.ai/docs/en/concepts/python-reference_catboost_fit#save_snapshot) excludes snapshot parameters from `cv`.

To add trees starting from a completed model, pass the fitted model or its file as [`init_model`](https://catboost.ai/docs/en/concepts/python-reference_catboost_fit#init_model). The manual limits this to CPU and requires a matching problem type. This starts a new fit from the existing trees. See [baselines](prediction.md#baselines-and-model-sums) when the starting predictions come from a different model family.

Skipping [final categorical statistics](https://catboost.ai/docs/en/references/training-parameters/ctr#final_ctr_computation_mode) leaves a model unusable for prediction. Verify the [retained tree count](model-selection.md) before serving.
