# Why does CatBoost report 0.567 when the manual gives 1.7?

One row has one observed value and a prediction for each requested [quantile](https://catboost.ai/docs/en/concepts/loss-functions-regression#MultiQuantile). For probability `q`, an underestimate costs `q` times the absolute error. An overestimate costs `1 − q` times the absolute error. This asymmetric charge is called pinball loss.

With predictions of 8, 10 and 15 at levels 0.1, 0.5 and 0.9 and an observation of 12, the pinball losses are 0.4, 1 and 0.3.

- The [manual formula](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/docs/en/concepts/loss-functions-regression.md#L57-L59) sums across levels and divides by the sum of row weights. Here it gives **1.7**.
- The [metric loop](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/libs/metrics/metric.cpp#L2410-L2428) counts the row weight once per level. The [final division](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/libs/metrics/metric.cpp#L67-L70) therefore averages across levels. With `delta=0`, the reported metric is **1.7 / 3**. The [default delta](https://github.com/catboost/catboost/blob/11f80dc916287b76483e7b0a22311bbd50a4f823/catboost/libs/metrics/metric.cpp#L2374-L2381) of 0.000001 slightly reduces each absolute error in this example.

Reproduce the [CatBoost 1.2.10 check](sources.md) with one prediction vector per row.

```python
from catboost.utils import eval_metric

metric = "MultiQuantile:alpha=0.1,0.5,0.9"
eval_metric([12], [[8, 10, 15]], metric)               # [0.5666664333333333]
eval_metric([12], [[8, 10, 15]], metric + ";delta=0")  # [0.5666666666666665]
```

This checks the reported metric. It does not establish how the training algorithm scales gradients.

## What if quantiles cross?

At levels 0.1 and 0.9 with observation 10, predictions 11 and 9 give a mean loss of 0.9 with `delta=0`. Sorting them to 9 and 11 reduces the mean to 0.1. Record whether [scoring](scoring.md) used raw or sorted outputs. Check [interval coverage](uncertainty.md) separately.

The [regression support table](https://catboost.ai/docs/en/concepts/loss-functions-regression#usage-information) lists graphics processing unit (GPU) training for `Quantile` and central processing unit (CPU) training only for `MultiQuantile`. The [general metric list](https://catboost.ai/docs/en/features/loss-functions-desc) omits `MultiQuantile` even though the dedicated table marks it optimizable. See [hardware and speed](performance.md) for other device differences.
