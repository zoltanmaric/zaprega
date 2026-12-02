---
name: kedro
description: Surfaces the Kedro wiki guide during system design and when implementing, reviewing a pull request for, tracing, or visualizing a data pipeline. Applies when the task raises these questions even if nobody names Kedro.
---

# Kedro

Use the `llm-wiki` recall procedure to open `zaprega-wiki/knowledge/kedro/index.md` in Zaprega or its verified dependency copy. Follow the link for the design decision or pipeline change at hand.

Use the collapsed graph to review the public API. In review, identify any decision or handoff a reader cannot follow. During implementation, use that evidence to improve the operation and its typed result. Expand the public operation with the same steps its callers execute. Choose detail by the questions a reader needs to answer.

Trace each public node parameter from configuration through the registered pipeline. Decode serialized values after configuration overrides are applied and pass the domain type to every consumer. Exercise supported defaults and overrides through the real configuration boundary. A type hint alone does not establish the runtime type.

## Verify public dataset previews

When verifying a pipeline in Kedro-Viz, start a fresh Viz process for the release or run under review. Inspect the preview for every dataset shown on the collapsed public graph. Check what it contains, which release or run supplied it, and which numbers describe the displayed sample or the full dataset. Report empty or unavailable previews. Distinguish a dataset with zero records from a preview that failed to load.

In Zaprega, see [why this rule exists](../../../zaprega-wiki/sources/rule-provenance.md#kedro-viz-dataset-previews). In a consumer, the same entry is at `apm_modules/zoltanmaric/zaprega/zaprega-wiki/sources/rule-provenance.md#kedro-viz-dataset-previews` in the verified dependency.
