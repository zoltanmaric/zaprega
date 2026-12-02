---
description: Check public contracts and third-party extension decisions during implementation.
applyTo: "**"
---

Use domain types in public operations. When a name needs an explanation, say what the value represents at the call site. Check whether an existing domain type expresses that meaning before refining the name. Decode external values at entry and exercise that entry point. Inspect the value reaching the consumer. For configurable inputs, exercise defaults and overrides where supported. Use named fields for distinct results and a schema for tables with a known shape.

Before adding a project-local extension to a third-party tool, check its stock capabilities and supported configuration. Explain the remaining gap and maintenance cost, and obtain the owner’s agreement before implementing the extension.
