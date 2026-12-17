# Why does MultiQuantile differ from mean pinball loss?

One row has one observed value and a prediction for each requested [quantile](https://catboost.ai/docs/en/concepts/loss-functions-regression#MultiQuantile). For probability `q`, an underestimate costs `q` times the absolute error. An overestimate costs `1 − q` times the absolute error. This asymmetric charge is called pinball loss.

For example, with `MultiQuantile:alpha=0.1,0.5,0.9`, predictions of 8, 10 and 15 and an observation of 12 give losses of 0.4, 1 and 0.3. CatBoost **sums** them to 1.7, then averages row totals using row weights. A scorer that averages over the three levels reports 1.7 / 3 for this row. Compare on the same scale and the same predictions. The formula contains no penalty for crossing levels. Sorting predictions before scoring can change the loss.

For a second example, take predictions 11 and 9 at levels 0.1 and 0.9 with observation 10. The two losses sum to 1.8. Sorting the predictions gives 9 and 11 and reduces the sum to 0.2. Record whether [scoring](scoring.md) used the raw or sorted outputs. Check [interval coverage](uncertainty.md) separately.

The [regression support table](https://catboost.ai/docs/en/concepts/loss-functions-regression#usage-information) lists graphics processing unit (GPU) training for `Quantile` and central processing unit (CPU) training only for `MultiQuantile`. The [general metric list](https://catboost.ai/docs/en/features/loss-functions-desc) omits `MultiQuantile` even though the dedicated table marks it optimizable. See [hardware and speed](performance.md) for other device differences.
