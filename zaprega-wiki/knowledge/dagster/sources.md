# Dagster manual coverage and evidence

Status: source audit · Review: unreviewed · Updated: 2026-12-28

The [usage guide](index.md) draws on the written **Dagster 1.13.35** stable
manual as served on 2026-12-28. The [changelog](https://dagster.io/docs/about/changelog)
pairs this release with libraries on 0.29.35. The stable site also describes
preview, beta, superseded and removed APIs. See [release policy and upgrades](releases.md).
Links to the live manual can change after this reading.

## What was read?

Four AI agents divided the complete [written export](https://dagster.io/docs/llms-full.txt)
by section. The reading included prose, tables, inline examples, code,
generated signatures, parameter descriptions, migration notes and the
published release history. The guides group decisions by task. Follow
the linked reference for exhaustive signatures and provider settings.

| Stable section | Entries | Where to use it |
| --- | ---: | --- |
| Overview, getting started and basics tutorial | 1 + 8 + 8 | [First project](build-model.md) |
| Guides | 187 | [Review](build-review.md), [automation](build-automation.md), [quality](build-test.md) and [operations](build-operate.md) |
| Examples and best practices | 79 | [Integration choices](build-integrate-tools.md) and [execution boundaries](build-work-units.md) |
| Integrations, library references and external pipelines | 244 | [Provider directory](connect-directory.md) and [Pipes](connect-external-compute.md) |
| API, including Python, CLI, GraphQL and REST | 44 | [Definitions](api-definitions.md), [execution](api-execution.md), [CLI](api-cli.md) and [remote APIs](api-remote.md) |
| Deployment, including OSS and Dagster+ | 126 | [Self-hosted services](deploy-oss.md) and [hosted services](deploy-hosted.md) |
| Migration | 32 | [Workflow migration](migration.md) and [history](move-history.md) |
| About, including changelog and contribution guides | 9 | [Version selection](releases.md) |
| **Total** | **738** | Includes navigation pages and placeholders |

## How was completeness checked?

The [page list](https://dagster.io/docs/llms.txt), full export and union of
the sidebars in the stable HTML contained the same 738 documentation paths.
We retrieved all of them. We compared normalized article text with the
export and read the additional passages the comparison flagged. This
comparison can miss short formatting or symbol differences. The export
had 6,438,364 bytes and SHA-256
`96556e1542053e447901c1c19a7e3450a1d3ad19143121c13ce6e8476a4d442a`.

The [sitemap](https://dagster.io/docs/sitemap.xml) had 732 of those paths
plus a search page. The six other entries in the reading were the
[ETL sensor](https://dagster.io/docs/examples/full-pipelines/etl-pipeline/create-a-sensor),
[older freshness checks](https://dagster.io/docs/guides/test/data-freshness-testing),
[resource authentication](https://dagster.io/docs/guides/build/external-resources/authenticating-to-a-resource),
[cloud connections](https://dagster.io/docs/guides/build/external-resources/connecting-to-cloud-services)
and the two placeholders below.

- **45 entries had no exported body.** These include section indexes and
  heading-only pages. We checked their HTML and followed the indexed child pages.
- **Two entries contained only TODO.** [Component troubleshooting](https://dagster.io/docs/guides/build/components/building-pipelines-with-components/troubleshooting-components)
  and [workspace YAML migration](https://dagster.io/docs/guides/build/projects/workspaces/migrating-workspace-yaml)
  provide no procedure in this edition.
- **Two publishing gaps required recovery.** The changelog cut off mid-sentence
  in 1.1.8. We checked that section in the [tagged release notes](https://github.com/dagster-io/dagster/blob/1.1.8/CHANGES.md).
  Section 6 of the [Looker guide](https://dagster.io/docs/integrations/libraries/looker)
  exposed file references. We read examples 9–12 in the [tagged example directory](https://github.com/dagster-io/dagster/tree/1.13.35/examples/docs_snippets/docs_snippets/guides/components/integrations/looker-component).

## What was verified separately?

The [worked example](walkthrough.md) used synthetic inputs with three and zero
output rows. The [local checks](verification.md) tested whether downstream work
ran after invalid data. The [browser trial](trial.md)
covered graph views, sample rows and recovery. An in-process test combined table updates and per-item retries. We also inspected the
matching AWS library. These observations apply to the stated versions and paths.

The scope was written documentation. We inventoried image references without
reviewing each image individually. Embedded videos, courses, third-party
manuals and the full source of linked repositories were outside this reading.
We did not execute every example, connect provider accounts or test Dagster+
or cloud infrastructure. Hosted behavior and service limits come from the
manual. Check the effective deployment before relying on them.
