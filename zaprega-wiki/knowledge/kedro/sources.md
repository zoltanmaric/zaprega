# Kedro 1.8.0 manual and review limits

## Coverage

The original review retrieved 160 pages from the [1.8.0 manual](https://docs.kedro.org/en/1.8.0/) and checked the version marker on each. The set comprised 93 authored pages outside deployment, 18 deployment pages and 49 generated API pages. The [tagged source](https://github.com/kedro-org/kedro/tree/1.8.0/docs) supplies authored examples and diagrams. The API pages expand Python docstrings.

The revisit compared the original paths with the [versioned sitemap](https://docs.kedro.org/en/1.8.0/sitemap.xml), mapping its canonical `/stable/` paths to `/1.8.0/`. All 160 matched. The home page linked 151. The other nine were seven execution diagrams including [kedro run](https://docs.kedro.org/en/1.8.0/diagrams/kedro-run/), the [Marimo guide](https://docs.kedro.org/en/1.8.0/integrations-and-plugins/marimo/) and [documentation build instructions](https://docs.kedro.org/en/1.8.0/readme/).

## What the checks establish

- [Typed outputs](catalog.md#type-the-values-of-a-multi-output-node) used Kedro 1.8.0, pandas 3.1.2, Pandera 0.36.0 and Pydantic 2.14.4. A synthetic node returned a frame, a summary and a string. Strict mypy 2.4.1 with the Pandera plugin accepted the function. Runtime checks rejected a negative count and a missing total. A fresh local catalog reloaded Parquet and JSON for explicit validation. This check did not compare backends.
- [Three named outputs](catalog.md#keep-a-report-alongside-a-table) used Kedro 1.8.0, [kedro-datasets 10.0.0](https://pypi.org/project/kedro-datasets/10.0.0/) and Polars 2.0.0. A synthetic node returned a typed dictionary with one row, a count and a short HTML string. The check saved each value locally, reopened it through a new catalog and called available preview methods. It did not test browser rendering, remote access, bundled assets or byte preservation.

- [Batch replay](tracing.md#worked-batch-trace) separates the effect of replacing an archive from changing a cutoff. The original two-process check used versioned adapters from `kedro-datasets` 10.0.0.
- [Incremental loading](partitions.md#a-late-file-below-the-checkpoint) used fresh 10.0.0 adapters and a local filesystem. A two-node [rejection test](partitions.md#will-a-rejected-file-be-retried) used Kedro 1.8.0’s sequential runner and checked the saved checkpoint and a fresh load. Custom comparisons and remote consistency were outside the checks.
- [Reruns](execution.md#can-an-existing-result-be-stale) compare the slicing tutorial’s `run_only_missing()` with the 1.8.0 runner’s `only_missing_outputs` argument. An existing output can survive a parameter change.
- [Catalog lookup and validation](catalog.md) cover an absent key and the dependency needed to gate a write. The [worker hook trial](api.md#where-do-the-guides-and-release-disagree) records platform and process start method.
- [Preview and Workflow evidence](previews.md) uses Kedro-Viz 12.6.0 documentation. The [caption and renderer checks](previews.md#what-does-previewing-first-96-rows-mean) use tagged source and package exports. They cover code inspection only. The product preview guidance describes design choices for reproducible examples.

The revisit checked selected passages, implementation details and examples. The path comparison measures coverage only. The original review treated upstream examples as documentation and inspected implementation selectively. Neither review covered external course videos, complete third-party manuals or production cloud trials.

## Capability audit

The audit revisited the 1.8.0 [factory guide](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_dataset_factories/), [namespace guide](https://docs.kedro.org/en/1.8.0/build/namespaces/) and [checkpoint recipes](https://docs.kedro.org/en/1.8.0/catalog-data/how_to_use_partitioned_and_incremental_datasets/). It inspected the Kedro 1.8.0 and `kedro-datasets` 10.0.0 release packages and ran local checks with Python 3.14 and filesystem-backed JSON.

- [Catalog resolver](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/io/catalog_config_resolver.py) — One factory created a name-derived file path. An explicit key saved to its own path.
- [Pipeline constructor and name mapping](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/pipeline/pipeline.py) — Two copies of a graph shared the mapped input and used different parameters and intermediates. Turning off dataset prefixes kept the catalog keys while changing node names.
- [Runner recovery](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/runner/runner.py#L305-L346) — The sequential runner suggested different starting nodes for the same failure when the preceding output switched between memory and file storage. The checks inspected the suggestions.
- [IncrementalDataset 10.0.0](https://pypi.org/project/kedro-datasets/10.0.0/) — In the release's `_list_partitions` and `confirm`, the custom comparator filters candidates and confirmation selects the last sorted path. A fresh adapter confirmed the repeated load with numeric comparison.

The [design choices](pipelines.md#how-to-design-a-kedro-project) combine Kedro’s [grouping guidance](https://docs.kedro.org/en/1.8.0/deploy/nodes_grouping/) with its [multi-tag slicing example](https://docs.kedro.org/en/1.8.0/build/slice_a_pipeline/). The separate [Kedro-Viz manual](https://docs.kedro.org/projects/kedro-viz/en/stable/kedro-viz_visualisation/#visualise-layers) describes dataset layers. This follow-up checked the published guidance without running Viz.

## Distributed execution checks

A targeted reading of the 1.8.0 documentation tree, CLI and session
implementation found the distributed recipe and platform examples linked
in [deployment](deployment.md#who-selects-the-runner). Searches of GitHub
and PyPI on 28 December 2026 found comparisons but no maintained Kedro
to Metaflow converter. The package names `kedro-metaflow` and
`metaflow-kedro` returned no PyPI records. This does not exclude other
integrations. The [Equilibrium Energy account](https://www.anaconda.com/blog/climate-tech-ml-ai-metaflow)
reports evaluating both tools and choosing Metaflow. It does not describe
combining them. The comparison checked the published Kedro-Airflow 0.11.0
wheel template, the Prefect 2 recipe and current provider documentation.
Neither scheduler ran in the experiment.

A Python 3.13 check used a two-node Kedro 1.8.0 pipeline with one intermediate
configured as a custom subclass of `MemoryDataset`. Before resolving the
entry, `validate_deployment_grouping` returned no errors. After accessing
`catalog[name]` it returned `ephemeral_boundary`. Saving 7 made it readable
in that catalog only. A second catalog from the same configuration reported
no value. The [dataset inspection code](https://github.com/kedro-org/kedro/blob/1.8.0/kedro/inspection/grouping.py#L177-L274)
distinguishes a dataset object from a configuration. This reproduced the
class-resolution issue seen in the [five-graph trial](../../investigations/kedro-metaflow-integration.md#what-the-experiments-established).

With Kedro 1.8.0 and Kedro-Viz 12.6.0, a named three-node sequential
pipeline wrote three completion events. A separate ThreadRunner run
warned and produced no event file. The check inspected the file and
[selection predicate](https://github.com/kedro-org/kedro-viz/blob/v12.6.0/package/kedro_viz/integrations/kedro/hooks_utils.py#L132-L189).
It did not verify rendering for partial runs.
