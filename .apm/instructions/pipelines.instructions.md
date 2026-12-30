---
description: Use Kedro when designing, implementing and reviewing changes to data pipelines.
applyTo: "**"
---

Implement new and changed data pipelines with Kedro. Use the Kedro skill and the executable graph during design, implementation and PR review. Revisit the graph for an internal fix when it changes a dependency, data contract, operation boundary or other behavior the graph expresses.

For a product’s core pipelines, make the executable graph reachable from the product. When a change affects a visible handoff, use that graph in the reviewer handoff.

Name Kedro objects for what they produce. Use `_node` for one node, `_nodes` for a collection and `_pipeline` for a pipeline. In an explicit registry, build each pipeline once before returning the mapping so each alias points to a named pipeline.

Where practical, use the same domain name for a Kedro dataset, its node input parameter and its Pandera schema. For example, pass `delivery_outcomes` as `delivery_outcomes: DataFrame[DeliveryOutcomes]`.

Write Kedro nodes and configuration vertically, with trailing commas. Keep simple expressions compact.

Before mapping each existing dataset to a new one, ask which handoffs you can merge, remove or reroute. Keep intermediate calculations in memory when no consumer needs a saved copy.

Preserve each dataset’s logical type across save and load. A fresh reader must recover the type the producer returned. Make domain transformations explicit in the graph.

Repeat small, readable values such as identifiers, names, counts and measurements when they help readers, avoid unnecessary joins or enable independent processing. Store large or opaque payloads, such as sequences and binary objects, once and reference them. Avoid copying entire upstream results without a concrete benefit.

Prefer Parquet for collections of observations, measurements, decisions and results. Prefer JSON for individual documents, configuration, provenance and publication manifests. Choose other formats when they better serve the reader. Preserve original files and rich tool reports in their native formats.
