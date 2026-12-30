# Steps to Create an Azure Databricks Service

1. Go to **portal.azure.com** and sign in.

2. Click **Create a resource** → search **Azure Databricks** → select it → click **Create**.

3. **Subscription**: Select your Azure subscription.

4. **Resource group**: Click **Create new** → name it (e.g., `Databricks-course-RG` [dea-course-rg]) → **OK**.

5. **Workspace name**: Enter a name (e.g., `databricks-course-ws`).

6. **Region**: Select the region closest to you (e.g., UK South [South Inida]).

7. **Pricing tier**: Select **Premium** (needed for RBAC, Databricks SQL, Delta Live Tables, Unity Catalog).

8. **Workspace type**: Select **Hybrid** (for custom compute provisioning).

9. **Managed resource group**: Enter a name (e.g., `databricks-course-managed-rg`).

10. Click **Next: Networking**.

11. **Deploy workspace in private network?** → Select **No**.

12. **Create custom virtual network?** → Select **No**.

13. Click **Next: Encryption** → leave defaults as is.

14. Click through **Security + compliance** and **Tags** → leave as default/empty.

15. Click **Review + create**.

16. Wait for validation to pass → click **Create**.

17. Wait for deployment to finish (~3-4 minutes).

18. Click **Go to resource**.

19. Click **Launch workspace** → signs in automatically via Azure AD / Microsoft Entra ID SSO.

Done — your Azure Databricks workspace is created and launched.

----
Basics
Workspace name databricks-course-ws
Subscription Jay_Enterprise_Subscription
Resource group dea-course-rg
Region South India
Pricing Tier premium
Workspace type Hybrid
Managed Resource Group name databricks-course-managed-rg

Networking
Deploy Azure Databricks workspace with Secure Cluster Connectivity (No Public IP) No
Deploy Azure Databricks workspace in your own Virtual Network (VNet) No

Rest all default
Encryption
Enable Infrastructure Encryption No
Enable CMK for Managed Disks No
Enable CMK for Managed Services No

Security & compliance
Compliance Security Profile No

Compliance Standards
Enhanced Security Monitoring No
Automatic Cluster Update No



----
## Illustration: Setup Flow

```mermaid
flowchart TD
    A[Sign in to portal.azure.com] --> B[Create a resource -> Azure Databricks]
    B --> C[Select Subscription]
    C --> D[Create/Select Resource Group]
    D --> E[Enter Workspace Name]
    E --> F[Select Region]
    F --> G[Select Pricing Tier: Premium]
    G --> H[Select Workspace Type: Hybrid]
    H --> I[Set Managed Resource Group]
    I --> J[Networking: No private network, No custom VNet]
    J --> K[Encryption: Keep defaults]
    K --> L[Review + Create]
    L --> M[Validation Passes]
    M --> N[Deployment ~3-4 min]
    N --> O[Go to Resource]
    O --> P[Launch Workspace via Azure AD SSO]
```

## Illustration: Resulting Azure Resources

```mermaid
flowchart LR
    subgraph Sub[Azure Subscription]
        subgraph RG["Databricks-course-RG"]
            DBX[Azure Databricks Service]
        end
        subgraph MRG["Databricks-course-managed-RG"]
            ST[Storage Account]
            VNET[Virtual Network]
            VM[Compute / VMs]
        end
    end
    DBX -.manages.-> MRG
```

> **Note:** GitHub, VS Code, and Kiro render Mermaid diagrams as visual flowcharts automatically when previewing the `.md` file.

For an official architecture diagram, see Microsoft's [Azure Databricks high-level architecture](https://learn.microsoft.com/en-in/azure/databricks/getting-started/high-level-architecture) page.
