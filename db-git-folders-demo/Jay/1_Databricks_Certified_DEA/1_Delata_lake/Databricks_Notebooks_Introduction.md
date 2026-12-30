# Databricks Notebooks — Introduction

## Overview
A Databricks notebook is a collection of **cells** that execute commands on a Databricks cluster. It offers a Jupyter-style environment with extra features to streamline development.

---

## 1. Start the Cluster

1. Go to **Compute** in the sidebar.
2. If the cluster shows as **terminated**, click the **Play (▶)** button to start it → **Confirm**.
3. You can create the notebook while the cluster is starting.

---

## 2. Understand the Workspace Folder Structure

Under **Workspace**, there are three default folders:

| Folder | Purpose |
|---|---|
| **Repos** | Git integration (legacy feature, being replaced by **Git folders**) |
| **Users** | Each user with workspace access gets their own folder |
| **Shared** | Resources/notebooks shared with all workspace users |

---

## 3. Create a Notebook

1. Navigate to your **Users** folder.
2. (Optional but recommended) Create a folder structure to stay organized, e.g.:
   ```
   Users/<your-username>/Databricks-course/Introduction-to-notebooks/
   ```
3. Right-click the target folder → **Create** → **Notebook**
   *(or use the* **Create** *button top-right)*
4. Rename the notebook meaningfully, e.g. `01.notebooks_introduction`.

> **Tip:** Databricks has a **tab preview** feature for multiple open notebooks — can be toggled on/off for a simpler UI.

---

## 4. Set Default Language

- Each notebook has a **default language** (Python, SQL, Scala, R).
- This applies to all cells **unless overridden per cell** using magic commands.
- For this course: select **Python** as the default.

---

## 5. Attach Notebook to Cluster

- Click **Connect** → select your cluster (e.g., `Databricks-course-cluster`).
- A notebook **must be attached to a running cluster** to execute any code.

---

## 6. Running Cells

| Action | Method |
|---|---|
| Run current cell | Click **▶ (Play)** button, or **Shift + Enter** |
| Run current cell (stay in place) | Doesn't auto-create new cell unless using Shift+Enter |
| Run selected cells only | **Run** menu → **Run selected cells** |
| Run entire notebook | **Run** menu → **Run all**, or the **Run All** button |
| Run only selected line(s) within a cell | Select the text → **Ctrl + Shift + Enter**, or dropdown → **Run selected text** |
| View all keyboard shortcuts | **Help** menu → **Keyboard shortcuts** |

- **Shift + Enter**: runs the current cell and creates/moves to the next cell.
- Hovering between cells shows **+** options to insert a **code** or **text (markdown)** cell above/below.

---

## 7. Markdown (Documentation) Cells

- Start a cell with **`%md`** to turn it into a documentation/text cell.
- Removing `%md` converts it back into a code cell.
- Markdown syntax supported:
  - `#` → Header 1, `##` → Header 2, etc.
  - `-` → Bullet point
  - Supports bold, italic, images, links, etc.
- The notebook UI also provides **formatting icons** (headers, bold, italic, bullet lists) as shortcuts for markdown syntax — though typing markdown directly is often faster.

**Example:**
```
%md
# Introduction to Notebooks
This is a plain text description.
- Bullet point one
- Bullet point two
```

---

## 8. Multi-Line Cells & Partial Execution

- A single cell can contain multiple lines/statements.
- **Shift + Enter** executes **all lines** in the cell.
- To execute **only one selected line/statement**: select it → **Ctrl + Shift + Enter** (or dropdown → **Run selected text**).

---

## 9. Mixing Languages in One Notebook (Magic Commands)

- Default notebook language can be **overridden per cell** using a **magic command**:
  - `%python`, `%sql`, `%scala`, `%r`
- You can also switch a cell's language via the **language dropdown** in that cell.
- Example:
  ```sql
  %sql
  SELECT * FROM some_table;
  ```
- SQL cells return results as a **table/row set**.
- **Run All** executes every cell regardless of language — Python, SQL, and Scala cells can coexist and all run together.

> This is a key strength of Databricks notebooks: **mixing multiple languages in a single notebook.**

---

## 10. Menu Options

### File Menu
| Option | Purpose |
|---|---|
| **Import** | Import files/folders from local machine or a URL |
| **Export** | Export notebook as `.ipynb`, HTML, source file (`.py`/`.sql`/`.scala`), or `.dbc` (Databricks proprietary format) |
| **Clone** | Create a copy of the current notebook |

### Edit Menu
- Copy, delete, format cells/files, etc.

### View Menu
- **Cell Layout** options — e.g., view code and results **side by side** instead of the default stacked layout.

### Run Menu
| Option | Purpose |
|---|---|
| Run / Run All / Run selected | Execute cells |
| **Clear State** | Resets all variables/state in the notebook |
| **Clear Outputs** | Removes displayed results without resetting state |
| **Clear State and Outputs** | Resets both state and output display |
| **Clear State and Run All** | Full clean re-run of the notebook |

### Help Menu
- Keyboard shortcuts reference and more.

---

## 11. Side Panels

### Left Side Menu
| Panel | Purpose |
|---|---|
| **Table of Contents** | Auto-generated from markdown headings — lets you jump to sections quickly (reinforces the importance of documenting notebooks well) |
| **Workspace** | Browse/navigate other notebooks/folders **without leaving** the current notebook |
| **Catalog** | Browse tables/volumes in Unity Catalog / Hive Metastore directly from the notebook |

### Right Side Menu
| Panel | Purpose |
|---|---|
| **Comments** | Leave comments for collaborators on the notebook |
| **MLflow Experiments** | View ML experiment runs linked to this notebook |
| **Version History** | Auto-saved version snapshots; can view/restore previous versions |
| **Variables** | View currently defined variables in the notebook session |
| **Environment** | Serverless compute environment details (serverless only) |
| **Assistant** | AI assistant — accessible here, from the top bar, and within individual cells |

> **Important:** Notebook **Version History** is a convenience feature for solo work. For **team collaboration**, use **Git** for proper version control instead of relying on built-in version history.

---

## 12. Other Top-Bar Options

- **Schedule**: Run the notebook on a schedule via **Databricks Jobs / Lakeflow Jobs**.
- **Share**: Share the notebook with other users who have workspace access.

---

## Key Concepts Summary

| Term | Meaning |
|---|---|
| **Cell** | A single unit of code or markdown text in a notebook |
| **Magic command** | `%sql`, `%python`, `%scala`, `%md` — overrides the cell's language |
| **%md** | Marks a cell as markdown/documentation instead of code |
| **DBC file** | Databricks' proprietary notebook export format |
| **Table of Contents** | Auto-built navigation from markdown headers |
| **Version History** | Built-in auto-versioning (not a Git replacement) |

---

## Best Practices

- Organize notebooks in folders by course/project/section.
- Use **markdown headers** consistently — enables Table of Contents navigation.
- Use **Git** (Git folders) for real version control, not built-in version history.
- Use **Clear State and Run All** before finalizing/sharing a notebook, to confirm it runs cleanly end-to-end.
- Document notebooks well — headers, bullet points, and descriptions make large notebooks much easier to navigate.
