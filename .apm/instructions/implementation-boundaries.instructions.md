---
description: Check public contracts and third-party extension decisions during implementation.
applyTo: "**"
---

Use domain types in public operations. Decode external values at entry and exercise that entry point, including configuration overrides. Inspect the value reaching the consumer. Use named fields for distinct results and a schema for tables with a known shape.

Before adding a project-local extension to a third-party tool, check its stock capabilities and supported configuration. Explain the remaining gap and maintenance cost, and obtain the owner’s agreement before implementing the extension.
