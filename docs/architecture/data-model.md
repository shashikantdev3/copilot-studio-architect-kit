# Data model and security design

The Dataverse tables Fernhollow Help uses from [module 05](../../modules/05-dataverse-and-security/README.md) on, and who can see what. All names use the `fhw` publisher prefix.

> **Status:** design. The tables are built by hand in module 05. They join `src/solutions/FernhollowCore` from a real export (challenge C05.1), not hand-written XML.

## 1. Tables

```mermaid
erDiagram
  fhw_request }o--o| fhw_asset : "about"
  fhw_request }o--o| fhw_vendor : "buy from"
  fhw_request {
    string fhw_requestnumber "Request number (primary)"
    string fhw_title "Title"
    choice fhw_category "IT, HR, Procurement"
    choice fhw_urgency "Low, Normal, Urgent"
    lookup fhw_asset "Asset"
    lookup fhw_vendor "Vendor"
    currency fhw_amounteur "Amount EUR"
    string fhw_requestedby "Requested by (email)"
    choice fhw_status "New, Needs approval, Approved, Rejected, Done"
    string fhw_internalnote "Internal note (secured)"
  }
  fhw_asset {
    string fhw_assettag "Asset tag (primary)"
    string fhw_devicetype "Device type"
    string fhw_model "Model"
    string fhw_owneremail "Owner email"
    choice fhw_region "North, Central, Coast, South"
    date fhw_purchasedate "Purchase date"
    choice fhw_assetstatus "In use, In repair, Loan pool, Due for replacement"
  }
  fhw_vendor {
    string fhw_vendorcode "Vendor code (primary)"
    string fhw_vendorcategory "Category"
    boolean fhw_approved "Approved"
    boolean fhw_safetycritical "Safety-critical items"
  }
```

| Table | Ownership | Why |
|---|---|---|
| Request | **User or team** | Rows belong to people. Access levels such as "own rows" and "my business unit" need user or team ownership. |
| Asset | **Organization** | Reference data for the service desk. Employees see their own devices through the asset API, not the table. |
| Vendor | **Organization** | Reference data. Everyone may read it, and only Procurement changes it. |

**Ownership cannot be changed later.** Choose it when you create the table ([Create and edit tables](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-entities-portal), 2026-08-31).

**Design choices:**

- **Requested by** is an email column, not the row owner. The flow that creates the row may run under a different identity from the requester (see module 04, credentials). Module 09 revisits this.
- **Amount EUR** is a currency column so the approval rule compares numbers, not text.
- **Status** is a choice, so reports and the autonomous agent in module 06 can filter on it.

## 2. Security roles

Access levels, from widest to narrowest: Organization, Parent: Child Business Unit, Business Unit, User, None. Table privileges: Create, Read, Write, Delete, Append, Append to, Assign, Share ([Security roles and privileges](https://learn.microsoft.com/en-us/power-platform/admin/security-roles-privileges), 2025-12-09).

Each custom role is added **on top of** Basic User, which gives the minimum privileges for the core tables.

| Role | Request | Asset | Vendor |
|---|---|---|---|
| **Fernhollow Employee** | Create, Read, Write: **User** (own rows). Append: User | Read: None | Read: Organization |
| **Fernhollow Service Desk** | Read, Write: **Business Unit**. Assign: Business Unit | Read, Write: Organization | Read: Organization |
| **Fernhollow Procurement** | Read, Write: **Business Unit** | Read: Organization | Create, Read, Write: Organization |
| **Fernhollow Agent Service** (the identity the agent flows use) | Create, Read, Write: Organization | Read: Organization | Read: Organization |

**Why the agent service role is wide:** the flow must create rows for any requester. The narrow user-level roles protect people browsing the data in apps. The agent's own checks (requester email, topic logic) protect the conversation. Name this trade-off in the [threat model](threat-model.md).

## 3. Column security

- **Internal note** on Request is a secured column. A column security profile **Fernhollow Service Desk notes** gives Read and Update to the service desk only.
- **Admins see it anyway:** "Data is never hidden from system administrators" ([Column-level security](https://learn.microsoft.com/en-us/power-platform/admin/field-level-security), 2026-09-21).
- A secured column with no profile assigned is visible only to system administrators.

## 4. Open questions (need a real test)

- Do Dataverse knowledge answers respect the chatting user's security roles? The [Dataverse knowledge page](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-dataverse) (2026-06-26) does not say. Challenge C05.3 tests it.
- Which identity owns rows that an agent flow creates? It depends on the flow's connection. Record what you see in module 05, task 6.
