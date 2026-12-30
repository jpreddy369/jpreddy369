# Creating an Azure Databricks Service

## Overview
This lesson covers the step-by-step process of creating and launching an Azure Databricks workspace within the Azure portal.

---

## Prerequisites
- Azure account (created in previous lesson)
- Access to Azure portal
- Browser (any modern browser)

---

## Step-by-Step Setup Guide

### Step 1: Access Azure Portal
1. Open your favorite browser
2. Navigate to **portal.azure.com**
3. Sign in using your Azure account credentials
4. You will be taken to the Azure portal home page

---

### Step 2: Create Azure Databricks Resource

#### 2.1 Initiate Resource Creation
1. Click **"Create a resource"** from the top left menu
2. Search for **"Azure Databricks"**
3. Select **Azure Databricks** from the search results
4. Click **"Create"** to open the setup wizard

---

### Step 3: Configure Basics (Subscription & Resource Group)

#### 3.1 Select Subscription
- Choose the appropriate subscription from the dropdown
- In most cases, there will be only one subscription available (e.g., "Azure subscription 1")

#### 3.2 Create Resource Group
- Click **"Create new"** to create a new resource group
- Enter a descriptive name (e.g., `Databricks-course-RG`)
  - **RG** = Resource Group (naming convention)
  - Use clear naming standards for easier future management
- Click **"OK"** to confirm

---

### Step 4: Configure Workspace Details

#### 4.1 Workspace Name
- Provide a meaningful name for your workspace
- Recommended naming format: `Databricks-course-WS`
  - **WS** = Workspace (naming convention)

#### 4.2 Region Selection
- Select the region closest to your location
  - **Benefits:** Reduces latency and improves cost efficiency
- Recommended regions: UK South, US East, Europe West (varies by location)
- If unsure, select **UK South**

---

### Step 5: Configure Pricing & Compute Type

#### 5.1 Pricing Tier Selection

**Two Pricing Tiers Available:**

| Feature | Standard | Premium |
|---------|----------|---------|
| Cost | Lower | Slightly Higher |
| Role-Based Access Control (RBAC) | ❌ | ✅ |
| Databricks SQL | ❌ | ✅ |
| Delta Live Tables (DLT) | ❌ | ✅ |
| Unity Catalog | ❌ | ✅ |

**Recommendation:** Select **Premium** tier for this course (required for advanced features)

**Note:** First-time users may be eligible for a **14-day free trial**

#### 5.2 Workspace Type Selection

**Two Workspace Types Available:**

| Feature | Serverless | Hybrid |
|---------|-----------|--------|
| Setup Speed | Quick and easy | Requires configuration |
| Compute | Databricks-managed serverless | Custom provisioning |
| Storage | Default included | Custom configuration |
| Infrastructure Setup | Minimal | Full control |
| Use Case | Quick start | Learning & full control |

**Recommendation:** Select **Hybrid** (this course emphasizes custom infrastructure provisioning)

---

### Step 6: Configure Managed Resources

#### 6.1 Managed Resource Group
- When Databricks provisions custom compute in Hybrid mode, it creates managed resources:
  - Default Storage Account
  - Virtual Network (VNet)
  - VMs and other compute resources
  
- Specify a resource group name for these managed resources
- Recommended name: `Databricks-course-managed-RG`
- If left blank, Databricks auto-generates a name (less manageable)

**Benefits of custom naming:**
- Easier resource identification
- Better cost tracking
- Simplified management

---

### Step 7: Configure Networking

#### 7.1 Network Configuration
- **Question:** "Deploy workspace in private network?"
  - **Answer:** Select **"No"** (for learning purposes)

#### 7.2 Virtual Network Configuration
- **Question:** "Create custom VNet?"
  - **Answer:** Select **"No"** (let Azure create automatically)

**Cost Considerations:**
- Private network deployment incurs additional charges
- Custom VNet setup has associated costs
- Keep both options as **"No"** to minimize costs during learning

---

### Step 8: Configure Encryption

#### 8.1 Encryption Settings
- Azure encrypts data **by default**
- Additional encryption/security features are available
- For this course: Leave all settings at **default**

**Note:** Additional encryption features have associated costs

---

### Step 9: Configure Security & Compliance (Optional)

- Review **Security and Compliance** settings
- These are typically left as default for learning purposes
- No configuration needed unless specifically required

---

### Step 10: Add Tags (Optional)

#### 10.1 Resource Tags
- Tags help track costs and billing
- Useful for cost allocation and resource management
- For this course: Can be left **empty**

---

### Step 11: Review & Create

#### 11.1 Validation
1. Click **"Review + Create"**
2. Azure validates your configuration
3. Wait for validation to complete successfully

#### 11.2 Deploy
1. Once validation succeeds, click **"Create"**
2. Deployment begins (typically takes **3-4 minutes**)
3. Monitor progress on the deployment page

---

### Step 12: Access Your Databricks Workspace

#### 12.1 Navigate to Resource
1. After deployment completes, click **"Go to resource"**
2. You will be redirected to the Azure Databricks service page

#### 12.2 Launch Workspace
1. Click **"Launch workspace"** button
2. Azure authenticates you using **Azure Active Directory (AD)** / **Microsoft Entra ID** SSO
3. You are automatically logged into your Databricks workspace

---

## Resources Created

After completing setup, the following resources are created in your Azure subscription:

| Resource | Purpose | Resource Group |
|----------|---------|-----------------|
| Azure Databricks Service | Main Databricks workspace | Databricks-course-RG |
| Storage Account | Default managed storage | Databricks-course-managed-RG |
| Virtual Network (VNet) | Network for compute resources | Databricks-course-managed-RG |
| VMs & Compute | Cluster infrastructure | Databricks-course-managed-RG |

---

## Finding Your Resources

### Method 1: Recent Resources
- Navigate to Azure portal home
- Look for resource in "Recent resources" list

### Method 2: Search
- Use the search bar at the top
- Type resource name (e.g., "Databricks workspace")
- Click on result to navigate

### Method 3: Resource Groups
- Click **"All resources"** in left menu
- Filter by resource group name
- Browse all resources within that group

---

## Key Concepts & Best Practices

### Naming Conventions
- Use clear, descriptive names for resources
- Include resource type abbreviations (RG, WS, etc.)
- Example: `Databricks-course-RG`, `Databricks-course-WS`
- **Benefits:**
  - Easier resource identification
  - Better cost tracking
  - Simplified team collaboration

### Cost Optimization
- Use **Standard** tier if advanced features not needed
- Avoid private network deployment for learning
- Avoid custom VNet setup unless necessary
- Leverage **14-day free trial** if eligible
- Monitor managed resources created by Databricks

### Security Considerations
- Azure Active Directory (AD) integration for SSO
- Role-based access control (RBAC) available in Premium tier
- Default encryption enabled
- Private network option available (at additional cost)

---

## Next Steps
- Familiarize yourself with the Databricks workspace interface
- Explore workspace navigation and UI
- Create your first notebook
- Set up compute clusters

---

## Summary Checklist

- ✅ Sign in to Azure portal
- ✅ Create Azure Databricks resource
- ✅ Select subscription
- ✅ Create resource group (naming convention applied)
- ✅ Name workspace (naming convention applied)
- ✅ Select region (closest to your location)
- ✅ Select Premium pricing tier
- ✅ Select Hybrid workspace type
- ✅ Configure managed resource group
- ✅ Configure networking (keep both as "No")
- ✅ Configure encryption (leave as default)
- ✅ Review and validate configuration
- ✅ Deploy (wait 3-4 minutes)
- ✅ Launch workspace
- ✅ Authenticate via Azure AD/Entra ID SSO
- ✅ Access Databricks workspace

---

## Glossary

| Term | Definition |
|------|-----------|
| **RG** | Resource Group - container for organizing Azure resources |
| **WS** | Workspace - Databricks workspace environment |
| **VNet** | Virtual Network - isolated network environment in Azure |
| **SSO** | Single Sign-On - authentication using Azure AD credentials |
| **AD / Entra ID** | Azure Active Directory / Microsoft Entra ID - identity service |
| **Hybrid Workspace** | Databricks workspace with custom compute provisioning |
| **Serverless Workspace** | Databricks workspace with managed compute (quick start) |
| **DLT** | Delta Live Tables - declarative data transformation framework |
| **RBAC** | Role-Based Access Control - permission management system |

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Cannot find resource in portal | Use search bar or navigate via "All resources" |
| Deployment taking too long | Normal deployment time is 3-4 minutes; refresh if needed |
| Login fails | Ensure Azure AD credentials are correct; check permissions |
| High costs | Verify private network/custom VNet not enabled; review resource group |

---

## Course Context
- **Course:** Databricks Certified Data Engineer Associate
- **Instructor:** Ramesh Ratan Swamy
- **Topic:** Setting up Azure Databricks infrastructure
- **Next Lesson:** Databricks workspace overview and navigation

---

*Last Updated: 2025*
*Notes compiled from: Databricks Certified Data Engineer Associate (Ramesh Ratan Swamy)*
