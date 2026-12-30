---
description: Shorten CI feedback time while preserving meaningful coverage.
applyTo: ".github/workflows/**"
---

When optimizing CI, measure elapsed time from the trigger until all relevant
results are available before and after the change. Compare total runner minutes.
Run independent checks in parallel when the time saved justifies the runner
minutes and repeated setup. Skip checks only when the change cannot affect
what they cover.

Remove redundant work and investigate slow tests before adding infrastructure,
caches or parallelism. Preserve checks that catch distinct, meaningful failures.
