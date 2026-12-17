# What does a missing trace tell us?

## Did the request enter the sample?

Trace sampling selects whole requests. A root override can change the rate. A nested override cannot force a tool call into the sample. Online scoring applies a second selection to logged traces. For 10,000 requests, 10% tracing and 20% scoring of all retained requests give about 200 scores in expectation, assuming successful delivery and scoring. Filtering to one version first changes the denominator. [Trace sampling](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/#sampling-traces) · [Online scoring](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/#automatic-online-quality-evaluation)

A 100% scoring rate can still miss the slowest requests. By default MLflow checks [trace eligibility](https://mlflow.org/docs/latest/genai/eval-monitor/automatic-evaluations/#trace-level-evaluation) five minutes after the trace **starts**. A six-minute request can be skipped. Set `MLFLOW_ONLINE_SCORING_DEFAULT_TRACE_COMPLETION_BUFFER_SECONDS` above the expected duration and compare scored and completed counts by latency.

[Session scoring](https://mlflow.org/docs/latest/genai/eval-monitor/automatic-evaluations/#session-level-evaluation) uses a different clock. Filters use the first trace. By default, five minutes of inactivity makes the session eligible. A later turn triggers re-evaluation and replaces the previous automatic results.

Even 100% sampling can lose traces during bursts. The [v3.12.0 Python exporter](https://github.com/mlflow/mlflow/blob/v3.12.0/mlflow/tracing/export/async_export_queue.py#L54-L77) discards a new task when the queue is full and limits warnings to one per 30 seconds. Warning counts therefore understate losses during sustained overload. Compare request counts with exported traces before interpreting failure rates. [Queue settings](https://mlflow.org/docs/latest/genai/tracing/prod-tracing/#asynchronous-trace-logging)

## Is a field missing or merely hidden?

- For [Bedrock streaming](https://mlflow.org/docs/latest/genai/tracing/integrations/listing/bedrock/), check that the caller consumed the stream. For [OpenAI streaming Chat Completions](https://mlflow.org/docs/latest/genai/tracing/integrations/listing/openai/), request `stream_options={"include_usage": True}` to obtain token counts. Missing usage gives no evidence of zero cost. MLflow [estimates cost](https://mlflow.org/docs/latest/genai/tracing/token-usage-cost/) from model pricing.
- Changing the [response preview](https://mlflow.org/docs/latest/genai/tracing/app-instrumentation/manual-tracing/#customizing-request-and-response-previews-in-the-ui) leaves the stored output intact. To redact content before export, configure [client-side span processors](https://mlflow.org/docs/latest/genai/tracing/observe-with-traces/masking/) and check nested spans too. A streaming [`output_reducer`](https://mlflow.org/docs/latest/genai/tracing/app-instrumentation/manual-tracing/#streaming) can leave raw chunks in span events. Inspect [attachments](https://mlflow.org/docs/latest/genai/tracing/observe-with-traces/multimodal/) separately. A short reference can point to the full binary data.

Creating a [custom view](https://mlflow.org/docs/latest/genai/tracing/observe-with-traces/custom-views/#creating-a-view) sends the selected trace’s span inputs, outputs and assessments to the Assistant. Choose a safe example. Reusing the layout on another trace requires no new Assistant call.

## Why did yesterday’s query stop matching?

An [archived trace](https://mlflow.org/docs/latest/genai/tracing/observe-with-traces/archive-traces/#what-changes-after-archival) can still open by ID but cannot accept new spans. Its span payload has moved out of SQL, so a filter such as `trace.text LIKE '%timeout%'` misses it. [Search](https://mlflow.org/docs/latest/genai/tracing/search-traces/#search-query-syntax) by trace metadata, status or tags instead. Record the [deployed version](https://mlflow.org/docs/latest/genai/tracing/track-environments-context/) at execution, use [mutable tags](https://mlflow.org/docs/latest/genai/tracing/attach-tags/) for triage and attach [feedback](https://mlflow.org/docs/latest/genai/tracing/collect-user-feedback/) with its human, code or judge source to the specific trace.

See [trace routing](traces.md) and [sources and limits](sources.md).
