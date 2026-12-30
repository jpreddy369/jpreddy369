# Unity Catalog — Object Model

## Overview
Unity Catalog introduces a **hierarchical object model** for organizing and governing all data and AI assets in Databricks. This lesson covers the structure from the top-level **Metastore** down to individual **tables, views, volumes, and functions**.

---

## Diagram: Unity Catalog Object Hierarchy

```mermaid
flowchart TD
    MS[("Metastore<br/>(Account-level, 1 per Azure region)")]
    MS --> C1["Catalog A<br/>(e.g., Dev)"]
    MS --> C2["Catalog B<br/>(e.g., Prod)"]

    C1 --> S1["Schema 1<br/>(aka Database)"]
    C1 --> S2["Schema 2"]

    S1 --> T1["Tables<br/>(Managed / External)"]
    S1 --> V1["Views"]
    S1 --> VOL1["Volumes<br/>(Managed / External)"]
    S1 --> F1["Functions"]

    MS -.-> SC["Storage Credential"]
    MS -.-> EL["External Location"]
    MS -.-> SVC["Service Credential"]
    MS -.-> CONN["Connection<br/>(Lakehouse Federation)"]
    MS -.-> SHARE["Share / Recipient / Provider<br/>(Delta Sharing)"]

    MS -.-> HMS["hive_metastore<br/>(pseudo-catalog, legacy)"]
    HMS --> HS["Schema"]
    HS --> HT["Tables / Views / Functions"]

    style MS fill:#2d5c8c,color:#fff
    style HMS fill:#999,color:#fff
```

---

## 1. Metastore — The Top-Level Container

- The **top-level container** for all metadata in Unity Catalog.
- Lives at the **Databricks account level** (not workspace level).
- **One Metastore per Azure region** — this is a hard limit.
- **One or more Databricks workspaces** can be attached to a single Metastore.
- Can be paired with an **ADLS Gen2 container** as default storage at creation time.
- All other Unity Catalog objects (catalogs, schemas, tables, etc.) hang off the Metastore.

> ⚠️ **Important distinction:** Unity Catalog Metastore ≠ Hive Metastore. These are **two completely separate objects**, despite the similar name.

---

## 2. Catalog — New Concept in Unity Catalog

- A **logical container** within the Metastore used to organize datasets.
- **Did not exist** in the legacy Hive Metastore model.
- Common patterns for organizing catalogs:
  - One catalog **per business unit**
  - One catalog **per environment** (e.g., `dev`, `staging`, `prod`)

---

## 3. Schema (Database) — Second-Level Container

- Each catalog contains **one or more schemas**.
- **Schema = Database** — these terms are **synonymous** in Databricks.
- Historically called "database" in documentation; **current recommendation is to use "schema"** to avoid confusion with database *systems/platforms*.
- `CREATE DATABASE` still works in SQL, but `CREATE SCHEMA` is the preferred syntax going forward.

---

## 4. Objects Within a Schema

Each schema can contain:
- **Volumes**
- **Tables**
- **Views**
- **Functions**

### 4.1 Volumes
- Logical, high-level abstractions over **storage containers** (e.g., in ADLS Gen2).
- Two types:

| Type | Description |
|---|---|
| **Managed Volume** | Fully managed by Unity Catalog — access controlled via Unity Catalog **and** the cloud provider account |
| **External Volume** | Represents **existing data** in cloud storage managed **outside** Databricks, but **registered** in Unity Catalog so access is still governed through Databricks |

> **Use case for external volumes:** Receiving data from external applications (not Databricks) but still wanting Unity Catalog to control access to that data.

### 4.2 Tables
- Collections of data organized into **rows and columns**.
- Two types:

| Type | Metadata Managed By | Data Managed By | On `DROP TABLE` |
|---|---|---|---|
| **Managed Table** | Unity Catalog | Unity Catalog | Both metadata **and** underlying data are deleted |
| **External Table** | Unity Catalog | Cloud provider (outside Databricks) | Only the table **definition** is dropped — underlying data is **untouched** |

**Key rule:** All **managed tables** in Unity Catalog must be in **Delta format**. You **cannot** create a managed table in Parquet, CSV, JSON, etc. — those formats require an **external table**.

**Why use external tables:**
- Ideal when another tool (e.g., **Azure Data Factory**, **Fivetran**) produces the data, and Databricks only **consumes** it.
- You simply create an external table pointing at that data — Databricks doesn't own or manage the underlying files.

### 4.3 Views
- Logical queries defined over one or more tables (not physically stored data).

### 4.4 Functions
- Reusable logic (e.g., SQL/Python UDFs) registered within a schema.

---

## 5. Supporting Objects (For External Storage & Database Access)

These objects let Unity Catalog govern access to storage or databases **outside** the default Metastore storage.

| Object | Purpose |
|---|---|
| **Storage Credential** | Holds credentials needed to access cloud storage |
| **External Location** | Combines a storage credential + a path, to register access to a specific cloud storage location |
| **Service Credential** | Holds credentials for external **cloud services** (e.g., an AWS service) |
| **Connection** | Holds **read-only** credentials for external **database systems** (e.g., MySQL, PostgreSQL), used via **Lakehouse Federation** to query those systems directly from Databricks |

---

## 6. Delta Sharing Objects

Unity Catalog introduces three objects specifically to support **Delta Sharing** (secure data sharing across organizations/platforms):

| Object | Purpose |
|---|---|
| **Share** | A package of data assets to be shared |
| **Recipient** | The entity receiving shared data |
| **Provider** | The entity providing shared data |

---

## 7. Backward Compatibility with Hive Metastore

- Enabling Unity Catalog **does not block** access to the legacy **Hive Metastore**.
- Databricks provides **100% backward compatibility** via a **pseudo-catalog** named **`hive_metastore`**.
- This pseudo-catalog is **automatically created** in every Databricks workspace.
- You can create schemas, tables, views, and functions in `hive_metastore` just like in Unity Catalog — it also supports **managed** and **external** tables.

> ⚠️ Objects created under `hive_metastore` **do not** get Unity Catalog benefits: no improved governance, no data lineage, no enhanced data security.
> **Recommendation: avoid using `hive_metastore` for any new projects.**

---

## 8. Namespace Resolution — Accessing Objects

Because Unity Catalog introduces a hierarchical structure, object references follow a **three-level namespace**:

```
catalog_name.schema_name.table_name
```

### Examples

| Scenario | Reference Format |
|---|---|
| Unity Catalog table | `my_catalog.my_schema.my_table` |
| Legacy Hive Metastore table | `hive_metastore.my_schema.my_table` |
| Workspace **without** Unity Catalog enabled | `my_schema.my_table` (2-level — Hive Metastore is the **default** catalog) |
| Workspace **with** Unity Catalog enabled | Must use **3-level** namespace always |

---

## Quick Reference Table: Object Model Summary

| Level | Object | Scope | Notes |
|---|---|---|---|
| 1 | **Metastore** | Account-level, 1 per Azure region | Top-level container |
| 2 | **Catalog** | Within Metastore | New in Unity Catalog; organizes by business unit/environment |
| 3 | **Schema (Database)** | Within Catalog | "Schema" is the preferred term now |
| 4 | **Table / View / Volume / Function** | Within Schema | Tables & Volumes can be Managed or External |
| — | **Storage Credential / External Location / Service Credential / Connection** | Attached to Metastore | For accessing external storage/services/databases |
| — | **Share / Recipient / Provider** | Attached to Metastore | For Delta Sharing |
| — | **hive_metastore** (pseudo-catalog) | Workspace-level, legacy | Backward compatibility only — avoid for new projects |

---

## Key Takeaways

1. **Metastore** sits above everything — one per Azure region, shared across multiple workspaces.
2. **Catalog → Schema → Table/View/Volume/Function** is the standard 4-level hierarchy.
3. Always use **"schema"**, not "database" (though both work in SQL syntax).
4. **Managed tables = Delta format only.** Use **external tables** for other formats (CSV, Parquet, JSON) or when another tool owns the data.
5. **Dropping an external table** only removes the Unity Catalog definition — the underlying data survives.
6. Use the **three-level namespace** (`catalog.schema.table`) once Unity Catalog is enabled.
7. **`hive_metastore`** exists for backward compatibility only — don't use it for new work, since it misses out on governance, lineage, and security features.
