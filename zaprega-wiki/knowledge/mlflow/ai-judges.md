# Which part of the answer failed?

Suppose a retriever returns last year's refund policy and the agent quotes it faithfully. The answer can be grounded and still wrong. [Trace the request](traces.md) with a `RETRIEVER` span and root inputs and outputs, then ask separate questions.

- Did the documents address the question? [Retrieval relevance](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/rag/relevance/) can flag irrelevant results without a reference answer.
- Could the documents establish today's deadline? [Sufficiency](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/rag/context-sufficiency/) needs `expected_facts` or `expected_response`.
- Did the answer stay within the evidence? [Groundedness](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/rag/groundedness/) checks support in retrieved context. [Correctness](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/response-quality/correctness/) compares against the target.

For a tool-using agent, record `TOOL` spans. [Tool call correctness](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/tool-call/correctness/) can judge plausibility without labels. Supply `expected_tool_calls` and require ordering if the agent must check authorization before issuing a refund. [Efficiency](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/tool-call/efficiency/) looks for redundant calls.

## Can this check run on live traffic?

Use [automatic evaluation](https://mlflow.org/docs/latest/genai/eval-monitor/automatic-evaluations/) to sample incoming traces. Enabling a judge looks back at most one hour. Editing it does not rescore previous assessments. For a fair historical comparison, [rescore saved traces](ai-evaluation.md). To [align a judge](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/llm-judge/alignment/), collect human and judge assessments on the same traces with the same assessment name.

The general guide limits automatic evaluation to LLM judges. The [custom scorer guide](https://mlflow.org/docs/latest/genai/eval-monitor/scorers/custom/) documents an experimental exception for self-hosted [job containers](https://mlflow.org/docs/latest/self-hosting/job-containers/). Decorated `@scorer` functions can run there without network access. Class-based scorers still require offline evaluation. To block a response before delivery, see [gateway guardrails](ai-gateway.md).

[Sources and limits](sources.md)
