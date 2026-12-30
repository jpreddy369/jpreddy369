# Steps to Create a Databricks Cluster

## 1. Navigate to Compute

1. In the Databricks workspace sidebar, click the **Compute** icon.
2. Click **Create Compute** under the **All-Purpose Compute** tab.

## 2. Switch to Advanced Configuration

3. Toggle off **"Simple form"** to see all available configuration options.
4. Click the cluster name field and rename it (e.g., `Databricks-course-cluster`) — by default it uses your username.

## 3. Choose Cluster Policy

5. Under **Policy**, leave it as **Unrestricted** (5 built-in policies are available by default; custom policies you create also show up here).

## 4. Choose Single-Node or Multi-Node

6. Select **Single node** (sufficient for small data workloads, cheaper to run).

### If choosing Multi-Node instead:
   - Set **minimum** and **maximum** worker nodes (e.g., min = 1, max = 8) for autoscaling.
   - Autoscaling adds workers based on load but never exceeds the max.
   - Untick autoscaling to use a **fixed number of workers** — recommended for streaming workloads where scale-up delay is unacceptable.
   - Optionally enable **Spot instances** to use spare capacity at lower cost (risk: eviction when capacity is reclaimed — use only for non-critical workloads).

## 5. Select Access Mode

7. Choose **Single-user / Dedicated** access mode.
   - *(Databricks is renaming: Single-user → Dedicated, Shared → Standard, No-isolation shared stays the same.)*
   - Note: **Standard (Shared)** mode is **not supported** for single-node clusters.

## 6. Select Databricks Runtime Version

8. Choose **Standard** runtime (not ML) for data engineering work.
9. Select an **LTS (Long-Term Support)** version for stability — e.g., **16.4 LTS**.
   - LTS = released every 6 months, supported for 2 years with fixes.
   - Use latest non-LTS version only for development/experimentation.

## 7. Photon Acceleration (Optional)

10. Leave **Photon** unchecked for small workloads (it increases cost but speeds up large queries).

## 8. Select Node Type

11. Choose a small node type, e.g., **DS3_v2** (14 GB memory, 4 cores).
    - Avoid node types with a warning icon (unavailable in your region/subscription).
    - If unavailable, pick any similar 4-core node type.

## 9. Configure Auto-Termination

12. **Tick "Auto-terminate"** to avoid being charged for idle time.
13. Set inactivity timeout: **minimum 10 minutes**, recommended **20–30 minutes**.

## 10. Add Tags (Optional)

14. Add custom tags for billing/cost attribution (Databricks also adds some default tags automatically).

## 11. Advanced Options (Optional)

15. Configure as needed:
    - **Spark config** — custom Spark settings for all workloads on this cluster
    - **Environment variables**
    - **Logging path** — DBFS or Unity Catalog volume, for compliance/audit log retention
    - **Init scripts** — e.g., auto-install Python packages on cluster startup

## 12. Create the Cluster

16. Click **Create Compute**.
17. Monitor progress via the status icon or the **Event Log** tab.
18. Wait for cluster to start (~4 minutes typical). A **green dot** confirms it's running.

---

## Managing the Cluster (Post-Creation)

| Action | How |
|---|---|
| Find a cluster | Use search box on Compute page; filter by creator or pinned/favorited clusters |
| View cluster summary | Shows memory, cores, and DBU (Databricks Unit) billing rate |
| Terminate | Click the stop/terminate icon |
| Restart / Clone / Delete / Change permissions | Use the menu (⋮) next to the cluster |
| Edit configuration | Open cluster → click **Edit** (top right) |
| View attached notebooks | "Notebooks" tab on cluster details page |
| Install external libraries | "Libraries" tab |
| Investigate issues | "Event Log" tab — view detailed messages for start/stop/errors |
| View performance details | **Spark UI**, driver logs, and VM metrics |
| Check pricing | "Summary" tab — shows DBU/hour rate |

> **Note:** Some configuration changes (e.g., changing runtime version) require a cluster **restart**, which terminates any running jobs. You **cannot** convert a single-node cluster into multi-node via edit.

---

## Key Concepts

| Term | Meaning |
|---|---|
| **DBU** | Databricks Unit — the billing unit used for Databricks compute resources |
| **LTS** | Long-Term Support — stable runtime version, supported 2 years |
| **Photon** | Vectorized query engine; faster but costs more — best for large workloads |
| **Autoscaling** | Automatically adjusts worker node count between min/max based on load |
| **Spot/Preemptible instances** | Cheaper unused cloud capacity; can be evicted anytime |
| **Auto-termination** | Automatically stops cluster after N minutes of inactivity to save cost |

---

## What Happens on Termination

- Cluster **configuration is saved** (can restart later with same settings).
- All **VMs are released** — billing stops immediately.
- The cluster can be **restarted** anytime with the same config.
