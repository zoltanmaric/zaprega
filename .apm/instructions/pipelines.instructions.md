---
description: Use Kedro when designing, implementing and reviewing changes to data pipelines.
applyTo: "**"
---

Implement new and changed data pipelines with Kedro. Use the Kedro skill and the executable graph during design, implementation and PR review. Revisit the graph for an internal fix when it changes a dependency, data contract, operation boundary or other behavior the graph expresses.

For a product’s core pipelines, make the executable graph reachable from the product. When a change affects a visible handoff, use that graph in the reviewer handoff.

Write Kedro nodes and configuration vertically, with trailing commas. Keep simple expressions compact.
