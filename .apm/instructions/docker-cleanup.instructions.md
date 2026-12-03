---
description: Reclaim Docker disk space by removing dangling images.
applyTo: "**"
---

## Remove dangling Docker images

When a local Docker task needs disk space, you may run `docker image prune --force` without asking the user first. This permission covers dangling image cleanup on the local Docker engine.

[Rule provenance](../../zaprega-wiki/sources/rule-provenance.md#remove-dangling-docker-images)
