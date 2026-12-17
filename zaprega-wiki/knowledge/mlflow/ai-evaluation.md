# Did the agent improve, or did the test change?

To grade a saved answer again, pass its [trace to `mlflow.genai.evaluate`](https://mlflow.org/docs/latest/genai/eval-monitor/running-evaluation/traces/) without a prediction function. To test new code, run both versions on the same inputs with their respective [prediction functions](https://mlflow.org/docs/latest/genai/eval-monitor/running-evaluation/eval-examples/). Keep the [scorer version](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/versioning/) fixed. Regrading yesterday's traces cannot reveal how today's agent responds.

## What counts as one case?

An [expectation](https://mlflow.org/docs/latest/genai/assessments/expectations/) records the target, such as a refund deadline. [Feedback](https://mlflow.org/docs/latest/genai/assessments/feedback/) judges an observed answer. In a [shared review queue](https://mlflow.org/docs/latest/genai/assessments/review-queues/#review-traces-in-the-ui), the first completion clears the item for everyone. Check `completed_by` for the reviewer. A dataset record’s [inferred source](https://mlflow.org/docs/latest/genai/datasets/sdk-guide/#source-type-inference) can say `HUMAN` simply because the record includes expectations. Preserve the corrected deadline as the target when turning a failure into a [regression test](https://mlflow.org/docs/latest/genai/eval-monitor/regression-testing/).

The [managed dataset](https://mlflow.org/docs/latest/genai/datasets/sdk-guide/) requires a SQL backend. `merge_records` matches on input hashes and merges expectations and tags. If “Can I return this?” depends on purchase date, include that date in the agent's inputs. A tag alone cannot keep the two cases separate. If the date came from an earlier turn, [evaluate whole sessions](https://mlflow.org/docs/latest/genai/eval-monitor/running-evaluation/multi-turn/) using `mlflow.trace.session` or [simulate conversations](https://mlflow.org/docs/latest/genai/datasets/conversation-simulation/) from scenarios.

## Why did the comparison lose rows?

Experimental [`compare_evaluations`](https://mlflow.org/docs/latest/genai/eval-monitor/comparing-evaluation-runs/#how-rows-are-paired) pairs unique evaluation request IDs first, then hashes of inputs among the remaining rows. Inspect both lists of unpaired trace IDs and each scorer's `n_paired`. A scorer error on either side removes that pair for that scorer. Below six pairs it reports `insufficient_pairs`. A nonsignificant difference does not establish equivalence.

**Checked in MLflow Skinny 3.18.2.** In an isolated test of [the pairing function](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/genai/evaluation/comparison/utils.py#L135-L174), each run had seven rows, two sharing one request ID. Five paired by ID and the other two by distinct input hashes. The manual's warning about duplicate keys applies to ambiguity left after both passes. The [six-pair threshold](https://github.com/mlflow/mlflow/blob/v3.18.2/mlflow/genai/evaluation/comparison/paired_comparison.py#L20-L47) applies after pairing.

## Why can a confidence interval exclude zero while the check fails?

The [interval and test](https://mlflow.org/docs/latest/genai/eval-monitor/comparing-evaluation-runs/#when-the-interval-and-the-p-value-disagree) treat ties differently. The bootstrap interval estimates the mean change across all pairs. The significance test drops ties. With many unchanged answers, check `n_nonzero` before interpreting the result. `assert_improved` uses the direction of change and the p-value.

Next, [choose a judge](ai-judges.md) or [identify the application version](ai-versions.md). [Sources and limits](sources.md)
