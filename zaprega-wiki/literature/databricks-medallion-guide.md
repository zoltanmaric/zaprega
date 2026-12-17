# Databricks medallion guide

Read the AWS guide dated 2026-11-19, including the layer descriptions and
example. [What is the medallion lakehouse architecture?](https://docs.databricks.com/aws/en/lakehouse/medallion)

- **Ingest raw data to the bronze layer.** Bronze preserves the original
  data and its history for audit and reprocessing. It performs minimal
  validation and can add source metadata.
- **Validate and deduplicate data in the silver layer.** Silver validates,
  cleans, normalizes and can enrich data. The guide calls for a validated,
  non-aggregated representation and describes operations such as schema
  enforcement and deduplication.
- **Power analytics with the gold layer.** Gold models data for specific
  domains and consumers. Reporting measures, filtered views and aggregates
  are examples.

The guide recommends the pattern and makes it optional. It describes a
Databricks lakehouse and its transaction guarantees. Layer names alone give
no evidence of transaction support in a different storage system.

[Application to Medallion](../guides/medallion/layers.md)
