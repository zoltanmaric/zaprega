---
name: kedro
description: Surfaces the Kedro wiki guide during system design and when implementing, reviewing a pull request for, tracing, or visualizing a data pipeline. Applies when the task raises these questions even if nobody names Kedro.
---

# Kedro

Use the `llm-wiki` recall procedure to open `zaprega-wiki/knowledge/kedro/index.md` in Zaprega or its verified dependency copy. Follow the link for the design decision or pipeline change at hand.

Use the collapsed graph to review the public API. In review, identify any decision or handoff a reader cannot follow. During implementation, use that evidence to improve the operation and its typed result. Expand the public operation with the same steps its callers execute. Choose detail by the questions a reader needs to answer.

Trace each public node parameter from configuration through the registered pipeline. Decode serialized values after configuration overrides are applied and pass the domain type to every consumer. Exercise supported defaults and overrides through the real configuration boundary. A type hint alone does not establish the runtime type.

For a product pipeline review, open the product’s graph for the revision under review. Follow the affected operation’s output through its downstream readers, including forks. Give the reviewer the graph link, the dataset and operation names visible there, and one question they can answer by tracing the change. If the view is missing or stale, identify the affected revision and what you could verify from the registered pipeline. Use run-bound evidence for claims about a particular execution.
