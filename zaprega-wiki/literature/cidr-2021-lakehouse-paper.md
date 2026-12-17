# CIDR 2021 Lakehouse paper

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

[Application to Medallion](../guides/medallion/persistence.md)
