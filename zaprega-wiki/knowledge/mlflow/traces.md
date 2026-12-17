# Why did one request produce several traces?

A trace follows one execution. Each span records one operation within it. A run can hold metrics without creating a trace. Look in the experiment’s **Traces** tab even when there is no active run. [Tracing FAQ](https://mlflow.org/docs/latest/genai/tracing/faq/)

Suppose an endpoint retrieves documents, calls a model twice and checks the answer. Enable the [framework integration](https://mlflow.org/docs/latest/genai/tracing/integrations/) to see its internal calls. If the application owns the loop, put `@mlflow.trace` around the handler and use `mlflow.start_span` for custom work inside it. Two calls made without a common active parent can produce separate roots. [Manual instrumentation](https://mlflow.org/docs/latest/genai/tracing/app-instrumentation/manual-tracing/)

## Where did the parent disappear?

- **Worker thread.** Copy the Python context for each submission and run the worker inside it. In a concurrent server, use a context-local trace destination to route requests to different experiments. Switching the global active experiment can affect other requests. [Concurrency and routing](https://mlflow.org/docs/latest/genai/tracing/faq/)
- **HTTP service.** Capture tracing headers while the caller span is active and enter the received context before the downstream handler runs. Configure both ends with the same server and experiment. [Distributed tracing](https://mlflow.org/docs/latest/genai/tracing/app-instrumentation/distributed-tracing/#how-it-works)
- **AI Gateway.** Endpoint usage tracking creates a trace in the gateway experiment. For a [link from the agent](https://mlflow.org/docs/latest/genai/tracing/app-instrumentation/distributed-tracing/#ai-gateway-integration), also send `traceparent` from an active agent span. Look for a `gateway/<endpoint_name>` child span in the agent experiment. The full payload stays in the gateway experiment.
- **Next conversation turn.** Keep separate traces. Set the same `session_id` across turns and use `user` to group sessions by person. With automatic instrumentation, wrap the handler in `mlflow.tracing.context` to supply both fields. [Sessions](https://mlflow.org/docs/latest/genai/tracing/track-users-sessions/)

## When should the trace appear?

The [trace table](https://mlflow.org/docs/latest/genai/tracing/observe-with-traces/ui/) takes its status from the root span. A successful retry can leave a failed tool span inside an `OK` trace.

The [Codex hook](https://mlflow.org/docs/latest/genai/tracing/integrations/listing/codex/) exports after each turn. The [Claude Code integration](https://mlflow.org/docs/latest/genai/tracing/integrations/listing/claude_code/) waits for session exit. For a stuck operation, [`MLFLOW_TRACE_TIMEOUT_SECONDS`](https://mlflow.org/docs/latest/genai/tracing/faq/#q-the-model-execution-gets-stuck-and-my-trace-is-in-progress-forever) can export a partial trace marked `ERROR` while the application continues running.

## Which way does telemetry travel?

**Into MLflow.** For existing OpenTelemetry instrumentation, point the OTLP/HTTP exporter at the SQL-backed server’s `/v1/traces` endpoint and pass `x-mlflow-experiment-id`. The receiver supports HTTP from MLflow 3.6, with no gRPC endpoint. [Ingestion](https://mlflow.org/docs/latest/genai/tracing/opentelemetry/ingest/)

**Out of MLflow.** Configuring `OTEL_EXPORTER_OTLP_TRACES_ENDPOINT` directs MLflow traces to the collector alone by default. To keep the experiment copy too, set `MLFLOW_TRACE_ENABLE_OTLP_DUAL_EXPORT=true` before tracing. Changing the attribute names to `gen_ai.*` is a separate choice. [Dual export](https://mlflow.org/docs/latest/genai/tracing/opentelemetry/export/#dual-export)

Next check [what survives export and search](trace-coverage.md). [Sources and limits](sources.md)
