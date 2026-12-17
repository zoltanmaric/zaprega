# Why did the same endpoint return a different answer or bill?

The [AI Gateway](https://mlflow.org/docs/latest/genai/governance/ai-gateway/quickstart/) uses the FastAPI tracking server and a SQL backend. A [connection](https://mlflow.org/docs/latest/genai/governance/ai-gateway/api-keys/create-and-manage/) holds provider credentials. An endpoint routes requests. [Traffic splitting](https://mlflow.org/docs/latest/genai/governance/ai-gateway/traffic-routing-fallbacks/) distributes normal calls by weight. On errors or rate limits the gateway tries fallbacks in order. When [comparing agents](ai-evaluation.md), check which provider actually answered.

[Usage tracking](https://mlflow.org/docs/latest/genai/governance/ai-gateway/usage-tracking/) records requests as traces. Some providers or models lack token or cost data. A missing cost cannot establish zero spend. Gateway calls alone can also omit the [agent's tool loop](https://mlflow.org/docs/latest/genai/governance/ai-gateway/coding-agents/hermes-agent/).

## Which control stopped the call?

- [Guardrails](https://mlflow.org/docs/latest/genai/governance/ai-gateway/guardrails/) can block before the provider sees the input or after it produces an output. Both can return HTTP 400. Streaming skips output guardrails. If the gateway must block an unsafe answer before delivery, require a non-streaming request. A blocked output still incurs the model call.
- A [reject budget](https://mlflow.org/docs/latest/genai/governance/ai-gateway/budget-alerts-limits/) lets the crossing request finish and returns HTTP 429 on subsequent requests in the window. An alert sends a webhook. With a $100 limit and two workers each tracking $60 locally, neither sees the combined $120. The [Redis tracker](https://mlflow.org/docs/latest/genai/governance/ai-gateway/budget-alerts-limits/#budget-tracker-strategies) shares spend across workers. Even then the crossing request can take spend over budget.

[Sources and limits](sources.md)
