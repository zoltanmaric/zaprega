# Kedro 1.8.0 manual and review limits

## Coverage

The original review retrieved 160 pages from the [1.8.0 manual](https://docs.kedro.org/en/1.8.0/) and checked the version marker on each. The set comprised 93 authored pages outside deployment, 18 deployment pages and 49 generated API pages. The [tagged source](https://github.com/kedro-org/kedro/tree/1.8.0/docs) supplies authored examples and diagrams. The API pages expand Python docstrings.

The revisit compared the original paths with the [versioned sitemap](https://docs.kedro.org/en/1.8.0/sitemap.xml), mapping its canonical `/stable/` paths to `/1.8.0/`. All 160 matched. The home page linked 151. The other nine were seven execution diagrams including [kedro run](https://docs.kedro.org/en/1.8.0/diagrams/kedro-run/), the [Marimo guide](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/marimo/) and [documentation build instructions](https://docs.kedro.org/en/1.8.0/readme/).

## What the checks establish

- [Batch replay](tracing.md#worked-batch-trace) separates the effect of replacing an archive from changing a cutoff. The original two-process check used versioned adapters from `kedro-datasets` 10.0.0.
- [Incremental loading](partitions.md#a-late-file-below-the-checkpoint) used fresh 10.0.0 adapters and a local filesystem. A two-node [rejection test](partitions.md#will-a-rejected-file-be-retried) used Kedro 1.8.0’s sequential runner and checked the saved checkpoint and a fresh load. Custom comparisons and remote consistency were outside the checks.
- [Reruns](execution.md#can-an-existing-result-be-stale) compare the slicing tutorial’s `run_only_missing()` with the 1.8.0 runner’s `only_missing_outputs` argument. An existing output can survive a parameter change.
- [Catalog lookup and validation](catalog.md) cover an absent key and the dependency needed to gate a write. The [worker hook trial](api.md#where-do-the-guides-and-release-disagree) records platform and process start method.
- [Preview and Workflow evidence](previews.md) uses Kedro-Viz 12.6.0 documentation. The [caption and renderer checks](previews.md#what-does-previewing-first-96-rows-mean) use tagged source and package exports. They cover code inspection only. The product preview guidance describes design choices for reproducible examples.

The revisit checked selected passages, implementation details and examples. The path comparison measures coverage only. The original review treated upstream examples as documentation and inspected implementation selectively. Neither review covered external course videos, complete third-party manuals or production cloud trials.
