---
description: Reclaim Docker disk space by removing dangling images or unused build cache.
applyTo: "**"
---

## Reclaim local Docker disk space

When a local Docker task needs disk space, you may run either command without asking first.

- `docker image prune --force` removes dangling images.
- `docker builder prune --force` removes unused build cache.

This permission applies to the local Docker engine.

[Rule provenance](../../zaprega-wiki/sources/rule-provenance.md#remove-dangling-docker-images)
