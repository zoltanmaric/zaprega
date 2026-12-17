# Sources for the medallion guide

## Databricks medallion guide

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

## CIDR 2021 Lakehouse paper

Michael Armbrust, Ali Ghodsi, Reynold Xin and Matei Zaharia.
Read the introduction, motivation and proposed system design (§§1–3.1, Figures 1–2).
[Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics](https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf)

Sections 1–2 argue that copying data from a lake into a separate warehouse
adds storage and synchronization work. Extra extract, transform and load
steps can introduce failures and delay the availability of fresh data.

Section 3.1 describes a design with open-format files and a transactional
metadata layer that identifies the objects in each table version. Several
engines can read the stored data. The paper still expects teams to write
the logic that curates data for analysis.

These sections motivate reducing redundant copies between systems. They
give no bronze, silver or gold contract and provide no cost test for a single
pipeline intermediate.

## Google Cloud MLOps metadata

The [Google Cloud guide and review scope](../mlops/sources.md#google-cloud) cover feature reuse and execution records. For this guide, the key distinction is between locating a previous output and proving that another attempt can safely publish or reuse it.
