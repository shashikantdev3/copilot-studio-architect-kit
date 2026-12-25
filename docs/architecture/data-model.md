# Data model and security design

The Dataverse tables Fernhollow Help uses from [module 05](../../modules/05-dataverse-and-security/README.md) on, and who can see what. All names use the `fhw` publisher prefix.

> **Status:** design. The tables are built by hand in module 05. They join `src/solutions/FernhollowCore` from a real export (challenge C05.1), not hand-written XML.

## 1. Tables

```mermaid
erDiagram
  fhw_request }o--o| fhw_asset : "about"
  fhw_request }o--o| fhw_vendor : "buy from"
  fhw_request {
    autonumber fhw_requestnumber "Request number (primary)"
    string fhw_title "Title"
    choice fhw_category "IT, HR, Procurement"
    choice fhw_urgency "Low, Normal, Urgent"
    lookup fhw_asset "Asset"
    lookup fhw_vendor "Vendor"
    currency fhw_amounteur "Amount EUR"
    string fhw_requestedby "Requested by (email)"
    choice fhw_status "New, Needs approval, Approved, Rejected, Done"
    multiline fhw_internalnote "Internal note (secured)"
    multiline fhw_triagenote "Triage note (secured)"
  }
  fhw_asset {
    string fhw_assettag "Asset tag (primary, alternate key)"
    string fhw_devicetype "Device type"
    string fhw_model "Model"
    string fhw_owneremail "Owner email"
    choice fhw_region "North, Central, Coast, South"
    date fhw_purchasedate "Purchase date"
    choice fhw_assetstatus "In use, In repair, Loan pool, Due for replacement"
  }
  fhw_vendor {
    string fhw_vendorcode "Vendor code (primary, alternate key)"
    string fhw_vendorcategory "Category"
    boolean fhw_approved "Approved"
    boolean fhw_safetycritical "Safety-critical items"
  }
```

| Table | Ownership | Why |
| --- | --- | --- |
| Request | **User or team** | Rows belong to people. Access levels such as "own rows" and "my business unit" need user or team ownership. |
| Asset | **Organization** | Reference data for the service desk. Employees see their own devices through the asset API and the owner check in module 04, not the table. |
| Vendor | **Organization** | Reference data. Everyone may read it, and only Procurement changes it. |

**Ownership cannot be changed later.** Choose it when you create the table ([Create and edit tables](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-entities-portal), 2026-08-31).

**Design choices:**

- **Requested by** is an email column, not the row owner. The flow that creates the row may run under a different identity from the requester (see module 04, credentials). Module 09 revisits this.
- **Amount EUR** is a currency column so the approval rule compares numbers, not text.
  - The currency column uses the environment's base currency, and that cannot be changed later. Create the environment with EUR, or the label shows another currency. Another currency changes only the label, not the approval rule, so do not rebuild an environment for it.
- **Alternate keys** on Asset tag and Vendor code stop duplicates. They also let an import or a flow find the row by its business key. Without them, a dataflow import does not offer the lookup columns ([dataflow mapping](https://learn.microsoft.com/en-us/power-query/dataflows/get-best-of-standard-dataflows), 2026-11-09).
- **Request number** is an autonumber, so the flow never invents one. Load the sample rows while the column is still plain text, then switch it to autonumber. New requests start at `REQ-1000`, so they never collide with the sample rows.
- **Two note columns.** People and the approval flow write **Internal note**. Only the triage agent writes **Triage note**. With one shared column, the agent and the flow would overwrite each other.
- **Status** is a choice with the default **New**, so reports and the autonomous agent in module 06 can filter on it.

## 2. Security roles

Access levels, from widest to narrowest: Organization, Parent: Child Business Unit, Business Unit, User, None. Table privileges: Create, Read, Write, Delete, Append, Append to, Assign, Share ([Security roles and privileges](https://learn.microsoft.com/en-us/power-platform/admin/security-roles-privileges), 2025-12-09).

Each custom role is added **on top of** Basic User, which gives the minimum privileges for the core tables.

| Role | Request | Asset | Vendor |
| --- | --- | --- | --- |
| **Fernhollow Employee** | Read: **User** (own rows) | None | Read: Organization |
| **Fernhollow Service Desk** | Read, Write, Append, Assign: **Business Unit** | Read, Write, Append to: Organization | Read, Append to: Organization |
| **Fernhollow Procurement** | Read, Write, Append: **Business Unit** | Read: Organization | Create, Read, Write, Append to: Organization |
| **Fernhollow Agent Service** (the identity the agent flows use) | Create, Read, Write, Append, Assign: Organization | Read, Append to: Organization | Read, Append to: Organization |

The same table, one column per privilege, is in [src/data/security-roles.csv](../../src/data/security-roles.csv). Nobody gets Delete or Share.

**Why Append and Append to:** setting a lookup needs both. The role needs **Append** on Request and **Append to** on the table it points at. Without them, the flow can create a request, but not one with an asset or a vendor.

**Why employees can only read:** the agent flow creates every request, so employees never need Create or Write. If they had Write on their own rows, they could set Status to Approved themselves. That would break the policy rule "Nobody approves their own request".

**Why the agent service can assign:** the flow creates the row and then assigns it to the requester (module 05, task 6). Only then does "own rows" show an employee their requests. If the requester has no user in the environment, the row stays with the flow's identity.

**Not confirmed: the trigger privilege.** The Dataverse trigger page asks for user-level Create, Read, Write and Delete on the **Callback Registration** table ([trigger prerequisites](https://learn.microsoft.com/en-us/power-automate/dataverse/create-update-delete-trigger), 2026-05-29). We have not tested whether Basic User already includes it. If the triage agent's trigger fails in module 06, check this first ([verification](../verification.md), item 42).

**Why the agent service role is wide:** the flow must create rows for any requester. The narrow user-level roles protect people browsing the data in apps. The agent's own checks (requester email, topic logic) protect the conversation. Name this trade-off in the [threat model](threat-model.md).

## 3. Column security

**Internal note** and **Triage note** on Request are secured columns. Two column security profiles control them:

| Profile | Members | Internal note | Triage note |
| --- | --- | --- | --- |
| **Fernhollow Service Desk notes** | Service desk and Procurement | Read, Update | Read |
| **Fernhollow Agent notes** | The identity of the agent flows | Update | Update |

- **The agent can write notes, not read them.** An injected request can then not make the agent repeat an older note to a user.
- **Without the second profile, module 06 fails:** the flow and the triage agent could not write a note at all.
- **Admins see it anyway:** "Data is never hidden from system administrators" ([Column-level security](https://learn.microsoft.com/en-us/power-platform/admin/field-level-security), 2026-09-21).
- A secured column with no profile assigned is visible only to system administrators.

## 4. Test users

[src/data/people.csv](../../src/data/people.csv) lists 21 fictional people with their region, line manager and security role. Copy the pattern to your own test accounts. Two accounts are enough for this course:

| Your test account plays | Role | What it proves |
| --- | --- | --- |
| A field technician, for example Aino Virtanen | Basic User and Fernhollow Employee | Sees own requests only, and no notes |
| A service desk analyst, for example Mei Tanaka | Basic User and Fernhollow Service Desk | Sees the requests of the business unit, with notes |

## 5. Approvals: who decides

The [purchasing policy](../../src/knowledge/procurement-purchasing-policy.md) sets the bands. [src/data/approval-matrix.csv](../../src/data/approval-matrix.csv) holds the same bands for flows and tests.

| Total value (EUR, without VAT) | Approvers in order |
| --- | --- |
| Up to 500 | Line manager |
| 500.01 to 5,000 | Line manager, Procurement |
| 5,000.01 to 50,000 | Line manager, Procurement, Regional Director |
| Over 50,000 | Line manager, Procurement, Regional Director, Finance Director, and 3 quotes |

**How to find the person:** the line manager comes from the requester's row in `people.csv`, or from the **Get manager (V2)** action of the Office 365 Users connector in a real tenant. The Regional Director is the one for the requester's region.

**Two rules on top of the bands:**

- Nobody approves their own request. Their own manager takes that step. The Managing Director has no manager, so the Finance Director takes it.
- A safety-critical item from a vendor that is not approved always needs approval, whatever the amount.

**What the course builds:** module 06 builds the Procurement step only, for amounts above `fhw_ApprovalLimitEur`. Challenge C06.3 builds the full path. Until then, the design is stricter than the build. Say so in a review.

## 6. Open questions (need a real test)

- Do Dataverse knowledge answers respect the chatting user's security roles? The [Dataverse knowledge page](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-dataverse) (2026-06-26) does not say. Challenge C05.3 tests it.
- Which identity owns rows that an agent flow creates? It depends on the flow's connection. Module 05, task 6 assigns them to the requester. Record what you see.
