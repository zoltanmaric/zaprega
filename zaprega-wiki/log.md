# Knowledge log

## 2026-11-30 · Harness engineering

Ingested the [engineering method](harness-engineering.md), [design and review handoffs](design-and-review-handoffs.md), [distribution decision](harness-distribution.md) and [wiki memory trials](wiki-memory.md), with source digests in the [catalog](index.md#evidence).

## 2026-11-30 · Machine-learning operations

Added [ML release guidance](ml-releases.md) on portable artifacts, lineage, data checks and the limits of a serving trial.

## 2026-11-30 · Pull-request workflow

Recorded the shared [readiness policy and ownership of PR procedures](harness-distribution.md#what-to-extract-together).

## 2026-12-01 · Pull-request workflow

Recorded the [forecast cleanup behind the chisel decision](design-and-review-handoffs.md#decide-what-survives-exploration).

## 2026-12-01 · Pipeline engineering

Added [Kedro 1.8.0](knowledge/kedro/index.md) and its [source inventory](knowledge/kedro/sources.md). The guide traces a forecast and a batch measurement across graph definitions, stored versions and record keys, and identifies the run evidence each step needs.

The [Kedro skill](../.apm/skills/kedro/SKILL.md) makes the guide discoverable during system design and pipeline work. This is an explicitly chosen default. In two fresh Codex sessions, both system-design questions opened the guide. The forecast handoff answer used it to trace training and inference. The concurrent document rename answer stayed on HTTP semantics.

## 2026-12-02 · Pipeline engineering

Added a fresh-process check of every public dataset preview to the [Kedro skill](../.apm/skills/kedro/SKILL.md) and the [inspection guide](knowledge/kedro/index.md#inspecting-a-value-in-kedro-viz). [Rule provenance](sources/rule-provenance.md#kedro-viz-dataset-previews)
