---
description: Check public contracts and third-party extension decisions during implementation.
applyTo: "**"
---

Before building a new solution, check how the repository handles similar tasks. Start with the root and component READMEs and follow the documented command or code path. Reuse what works and identify the specific gap before adding another approach.

When naming or changing a domain concept, consult the component vocabulary linked from its README. Keep settled terms and relationships in the existing vocabulary. When they need a home, use an ONTOLOGY.md beside the component README and link it there. Give each concept a heading, define what one instance represents, and link to the owning contract for exact rules.

Name modules for the responsibility they own so readers can predict their contents. Name variables for what they represent in the domain. Prefer specific names over modules like `utils.py` or `models.py` and variables like `data` or `results`. Prefix private Python helpers with `_` and put them after public functions.

Name a table or collection for what one row or item represents to its consumer. Prefer the plural of that entity or relationship. If competing names imply different units, use an example that distinguishes them, such as one record with several matches. If rows include failed or skipped attempts, name the outcomes explicitly.

Use domain types in public operations. When a name needs an explanation, say what the value represents at the call site. Check whether an existing domain type expresses that meaning before refining the name. Decode external values at entry and exercise that entry point. Inspect the value reaching the consumer. For configurable inputs, exercise defaults and overrides where supported. Use named fields for distinct results and a schema for tables with a known shape.

In Python, type every table input and output with a named Pandera schema and every structured record with a Pydantic model. Use these types in function signatures. Define the row, column types, keys and required relationships. Prefer pandas for new tables. Introduce Polars when measured performance gains on a critical path justify it.

Require fields that determine meaning. Report missing or invalid values at entry. Validate inputs and new or changed outputs at runtime. An annotation or cast alone performs no validation. Pass validated values on without repeating checks on unchanged data. Keep raw dictionaries and untyped frames local to parsing or transformation. Serialize at storage and transport boundaries. Keep simple primitives when they express the full meaning and preserve native artifacts.

For multiple Kedro outputs, prefer a `TypedDict` over a positional tuple. Use a Pandera-typed frame or a Pydantic model for each nonprimitive value, including a model for a file reference. Leave the outer mapping unwrapped.

Before adding a project-local extension to a third-party tool, check its stock capabilities and supported configuration. Explain the remaining gap and maintenance cost, and obtain the owner’s agreement before implementing the extension.

Prefer brief disruption over adding complexity to keep an unpublished interface continuously available, unless a dependent workflow requires continuity.

Explain representation choices and the meaning of missing values in the model docstring. Document field-specific conventions in the field’s docstring. Include units and relevant measurement conditions in quantity names and docstrings. Preserve source column names at entry and explain their units and meaning in the schema. Keep model-specific encodings in model preparation.

In Python, prefer explicit keyword arguments wherever supported. Use keyword-only parameters for our functions and dataclasses.
