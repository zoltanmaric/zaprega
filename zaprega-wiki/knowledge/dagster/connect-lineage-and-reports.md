# Trace warehouse tables into dashboards and reports

Status: Dagster 1.13.35 documentation synthesis · Review: unreviewed · Updated: 2026-12-28

## Choose whether Dagster observes or refreshes the report

Start with the records the reporting system can discover. Load them as external assets so reviewers can follow warehouse tables into reports. Add executable assets where the integration can invoke refreshes and Dagster should own their schedule. For example, a warehouse table can feed an external dashboard through a semantic model whose refresh is executable. Match upstream keys to the warehouse or dbt keys so they appear as one lineage path. The graph gives a reviewer the object names and dependency path. Open the source application to inspect a dashboard or query its underlying rows. [External assets](https://dagster.io/docs/integrations/external-pipelines) · [dbt lineage](connect-dbt.md#wire-the-lineage-and-review-the-evidence)

| Provider | Inspect and configure |
| --- | --- |
| Looker | Use `LookerComponent` to discover dashboards, explores and views. Filter folders and optionally omit explores that no discovered dashboard uses. Configure `pdt_builds` for the persistent derived tables Dagster should build. Use a general translation for group or description and `translation.for_dashboard` for settings such as dashboard tags. [Looker component](https://dagster.io/docs/integrations/libraries/looker) · [Pythonic Looker](https://dagster.io/docs/integrations/libraries/looker/looker-pythonic) |
| Tableau | The workspace component supports workbooks, sheets and their data sources. Filter by workbook or project. Select published data sources or workbooks with embedded data sources to enable refresh, and use extracts for those refreshes. The Python guide also shows a run failure sensor that adds a data-quality warning to the provider's data source. It needs the Tableau data source ID. [Tableau component](https://dagster.io/docs/integrations/libraries/tableau) · [Pythonic Tableau](https://dagster.io/docs/integrations/libraries/tableau/tableau-pythonic) |
| Power BI | Materialize selected semantic models with `enable_semantic_model_refresh`. The workspace objects are external by default. The scan method affects which details the integration can import and whether it needs Power BI admin Scanner API access. [Power BI component](https://dagster.io/docs/integrations/libraries/powerbi) · [Pythonic Power BI](https://dagster.io/docs/integrations/libraries/powerbi/powerbi-pythonic) |
| Sigma | Filter workbook discovery before loading a large workspace. Column and upstream-lineage fetch options add provider requests. The graph reflects the metadata enabled at discovery and the cached workspace state. [Sigma integration](https://dagster.io/docs/integrations/libraries/sigma) · [Pythonic Sigma](https://dagster.io/docs/integrations/libraries/sigma/sigma-pythonic) |
| Omni | Load external assets from workspace metadata with the state-backed component. Refresh the snapshot and redeploy or reload the definitions when new external objects or relationships must appear in Dagster. [Omni component](https://dagster.io/docs/integrations/libraries/omni) |

For notebook outputs that a reviewer can open in the Dagster UI, use the [Dagstermill notebook asset](connect-runtime-integrations.md#make-an-executed-notebook-reviewable). A reporting integration and notebook asset can share the same upstream table. A report's lineage and an executed notebook's rendered output serve different review tasks.

## Send recorded lineage and checks to another catalog

OpenLineage exports events from a Dagster run to an external service. Choose one event path per instance. The open source setup offers an event log storage wrapper or a sensor. The Dagster+ guide uses a sensor. The sensor supports the guide's tag-based namespace routing. Add schema, column lineage and quality metadata to materialization or check events where the catalog needs those details. Sending events uses the evidence recorded in Dagster. [OpenLineage library](https://dagster.io/docs/integrations/libraries/openlineage)
