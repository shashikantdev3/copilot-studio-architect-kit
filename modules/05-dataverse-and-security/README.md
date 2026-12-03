# 05. Dataverse data model and security

| Cost | Time | Certification | Suggested week |
|---|---|---|---|
| `free-tier` `trial` `needs-licence` | 3 h | AB-410, AB-620 | 4 |

**What you will be able to do:**

- design Dataverse tables, columns and relationships for an agent, and choose the table ownership;
- design security roles and column security so people see only what they should;
- move the module 04 request flow from a SharePoint list to Dataverse;
- use a Dataverse table as knowledge, and know its limits.

**Before you start:**

- [Module 04](../04-tools/README.md): the **Create Fernhollow request** agent flow works.
- **An environment with Dataverse:** a trial environment, a managed developer environment, or a sandbox in an existing team or enterprise environment.
- **No environment yet?** Do task 1 and read the rest. The [data model](../../docs/architecture/data-model.md) is the reference answer.

## 1. The idea in plain words

**Why Dataverse:**

- In module 04 the requests went into a SharePoint list. That was quick, but a list has weak types, no real relationships and coarse security.
- **Dataverse** is the database behind Power Platform. It gives you:
  - typed columns;
  - relationships (a request is *about* an asset);
  - **security roles** that control who can create, read, change or delete each row.

**What changes for Fernhollow:**

- requests, assets and vendors become three tables;
- employees see their own requests;
- the service desk sees the requests of its area;
- only Procurement changes vendors.

**Why an architect cares:** the agent is only as safe as the data access behind it. If the flow writes with a powerful identity, and the agent reads with another, you must know exactly who can see what.

## 2. Architect depth

### Tables, columns and relationships

Read the [data model](../../docs/architecture/data-model.md) first. It is the design you build in this module.

- **Primary column:** every table has one, used to show a row in lookups. For Fernhollow, use the business key: Request number, Asset tag, Vendor code. Its display name cannot be changed after you save the table ([Create and edit tables](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-entities-portal), 2026-08-31).
- **Choice columns** for fixed lists (category, urgency, status). The agent and reports can filter on them reliably.
- **Lookup columns** for relationships: Request to Asset, Request to Vendor.
- **Ownership:** "user or team" or "organization". It is chosen once, when you create the table:
  - user or team when rows belong to people;
  - organization for reference data.

### Security roles

- **Access levels:** Organization, Parent: Child Business Unit, Business Unit, User, None.
- **Privileges:** Create, Read, Write, Delete, Append, Append to, Assign, Share ([Security roles and privileges](https://learn.microsoft.com/en-us/power-platform/admin/security-roles-privileges), 2025-12-09).
- **Basic User:** start from it, then add a small custom role per job.
- **Least privilege:** give the narrowest level that still lets people do their job. "Organization" everywhere is the most common design mistake.

### Column security

- **Column security** hides a single sensitive column, such as an internal note, from everyone except people with a **column security profile**.
- Profiles grant Read, Read unmasked, Update and Create.
- **System administrators always see secured data** ([Column-level security](https://learn.microsoft.com/en-us/power-platform/admin/field-level-security), 2026-09-21). Column security is not a control against admins.

### Who is the agent when it writes?

The flow writes rows through a **connection**. That connection's identity, not the chatting user, needs the Create privilege.

**Design for it:**

- Give the flow's identity a dedicated role (Fernhollow Agent Service in the data model).
- Store the requester's email in a column of its own.
- Check in the topic that users only act for themselves.

Module 09 goes deeper into identity.

### Dataverse as knowledge

From [Add Dataverse knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-dataverse) (2026-06-26):

- **Tables:** up to 15 tables per knowledge source.
- **Dataverse search:** the agent must use it. An admin turns it on for the environment.
- **Synonyms and glossary:** add them so "harness" finds "fall-protection equipment".
- **Not confirmed:** whether answers respect the chatting user's security roles. The page does not say. Test it before you put sensitive tables behind an agent (challenge C05.3).

### Licensing and cost

| Item | What the docs say |
|---|---|
| Dataverse connector in flows | Listed as **Premium** for Copilot Studio, Power Apps and Power Automate ([Dataverse connector](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/)). Trial environments and premium licences cover it. Microsoft 365 licences alone do not. |
| Dataverse search for knowledge | Must be turned on by an admin, so the task is `needs-admin` in some team or enterprise environments |
| Dataverse knowledge for users with only Microsoft 365 Copilot Chat | Needs pay-as-you-go or a Microsoft 365 Copilot licence ([research notes, 3.4](../../docs/research-notes.md)) |
| Storage | Dataverse capacity is shared by the tenant. Routed developer environments do not use the tenant's Dataverse quota ([research notes, 2.2](../../docs/research-notes.md)) |
| Credits | Writing a row in an agent flow is one flow action (13 credits per 100 actions). Answering from Dataverse knowledge is a generative answer (2 credits). [Rates](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management), 2026-11-24 |

## 3. How it fits

```mermaid
flowchart LR
  user([Employee in Teams]) --> agent[Fernhollow Help]
  agent -- Raise a request --> flow[Agent flow<br/>Create Fernhollow request]
  flow -- "connection as<br/>Fernhollow Agent Service" --> req[(fhw_request)]
  req -- lookup --> asset[(fhw_asset)]
  req -- lookup --> vendor[(fhw_vendor)]
  agent -- "knowledge<br/>Dataverse search" --> vendor
  desk([Service desk app]) -- "role: Service Desk<br/>BU level + secured note" --> req
  emp([Employee app]) -- "role: Employee<br/>own rows only" --> req
```

## 4. Tasks

### Task 1: Review the data model

**Cost:** `free-tier` · **Time:** 20 min

1. Read the [data model](../../docs/architecture/data-model.md).
2. In your design file (from module 04), answer three questions:
   - Why is Request user-owned, but Vendor organization-owned?
   - What breaks if Request is organization-owned?
   - Which column would you add for your own team, and which type would you give it?

**Verify:** you can explain why "Requested by" is a column and not the row owner.

### Task 2: Create the three tables

**Cost:** `trial` · **Time:** 40 min

1. Open the **FernhollowCore** solution in Power Apps (make.powerapps.com, **Solutions**).
2. **New**, **Table**: create **Vendor** and **Asset** with **Organization** ownership, then **Request** with **User or team** ownership. Use the columns in the data model. Set the business key as each table's primary column.
3. On Request, add lookups to Asset and to Vendor.
4. Make **Internal note** on Request a secured column (column security on).

**Verify:**

- Each table shows the `fhw_` prefix.
- Request has two lookups.
- The solution lists three tables.

### Task 3: Load the sample data

**Cost:** `trial` · **Time:** 20 min

1. Load [vendors.csv](../../src/data/vendors.csv), then [assets.csv](../../src/data/assets.csv), then [requests.csv](../../src/data/requests.csv). For each table, use its **Import** menu and **Import data**. The order matters: Request looks up the other two.
2. Map the Asset tag and Vendor code columns in requests.csv to the lookups.

**Verify:**

- 14 vendors, 8 assets and 6 requests.
- REQ-0003 shows Vendor V-005 and Status **Needs approval**.

### Task 4: Security roles

**Cost:** `trial` · **Time:** 35 min

1. In the Power Platform admin center, open your environment, **Settings**, **Users + permissions**, **Security roles**.
2. Create **Fernhollow Employee**, **Fernhollow Service Desk**, **Fernhollow Procurement** and **Fernhollow Agent Service** with the privileges in the data model table. Add each to the FernhollowCore solution.
3. Create a column security profile **Fernhollow Service Desk notes** with Read and Update on Internal note.
4. If you have a second test user, give them only Basic User and Fernhollow Employee.

**Verify:**

- With a second user: they see only their own requests, and they see Internal note as empty or hidden.
- Without one: a screenshot of each role's Request row shows the levels from the data model.

### Task 5: Write the requests to Dataverse

**Cost:** `trial` · **Time:** 30 min

1. Open the **Create Fernhollow request** agent flow from module 04.
2. Replace the SharePoint "Create item" with the Dataverse **Add a new row** action on Request.
3. Set **Requested by** from the requester's email. Look up the asset by Asset tag, and the vendor by Vendor code, when given.
4. Keep the approval-limit rule. Respond to the agent with the request number and the status.

**Verify:**

- A new request from the test pane appears in the Request table with the right lookups.
- A 2,400 EUR Procurement request gets **Needs approval**.

### Task 6: Find out who owns the new rows

**Cost:** `trial` · **Time:** 10 min

1. Open the row created in task 5 and look at its **Owner**.
2. Compare it with the requester and with the flow's connection.

**Verify:** you wrote down, in your design file:

- who the owner is;
- what the Employee role will therefore show the requester;
- how you would fix it if needed (assign the row, or rely on Requested by).

This is a real design question with no single right answer. Record your choice in an ADR.

### Task 7: Vendors as Dataverse knowledge

**Cost:** `needs-admin` · **Time:** 25 min

1. Ask your admin to turn on **Dataverse search** for the environment, if it is off.
2. In Fernhollow Help, add knowledge, **Dataverse**, and choose **Vendor**.
3. Add synonyms: "harness" and "fall arrest" for "Fall-protection equipment".

**Verify:**

- "Is vendor V-014 approved for fall-protection harnesses?" answers **no**, citing the Vendor table.
- "Which approved vendors sell torque tools?" names V-005.

### Task 8: Export and read your diff

**Cost:** `trial` · **Time:** 15 min

Export and unpack both solutions ([CONTRIBUTING.md, step 5](../../CONTRIBUTING.md#5-export-your-work-as-readable-source)). In `git diff`, find:

- the three tables and their columns;
- the four roles;
- the column security profile.

**Verify:**

- No environment URL, user ID or email of a real person is in the diff. Run `python scripts/check_repo.py`.
- The tables are in **FernhollowCore**, not in FernhollowAgents ([ADR 0005](../../docs/architecture/adr/0005-two-solutions-and-source-format.md)).

## 5. Common mistakes

| Mistake | What happens | Fix |
|---|---|---|
| Every privilege at Organization level | Everyone sees every request | Start from the narrowest level that works |
| Wrong table ownership | You cannot give "own rows only" access, and it cannot be changed later | Decide ownership in the design, before you create the table |
| Requester stored only as the row owner | The owner is the flow's identity, not the person | A separate Requested by column |
| Trusting column security against admins | Admins still see the data | Keep truly secret data out of Dataverse, or out of admins' reach by process |
| Turning on Dataverse knowledge for a sensitive table without testing | Answers may show data the user should not see | Test with a low-privilege user first (C05.3) |
| Tables created in the default solution | They are missing from the export | Always create inside FernhollowCore |

## 6. Interview questions

1. *User-owned or organization-owned table?* User or team when rows belong to people and access depends on that. Organization for reference data that everyone reads and a few people change. It cannot be changed later.
2. *How do you make sure an employee sees only their own requests through the agent and in apps?* User-level read in their role. The flow writes with its own service identity, and stores the requester in a column. The topic only acts for the signed-in user. Test with a low-privilege user.
3. *Does column security hide data from admins?* No. System administrators always see it.
4. *SharePoint list or Dataverse for agent data?* A list is fine for a pilot. Dataverse is the better choice when you need:
   - typed columns and relationships;
   - row-level security;
   - business rules;
   - ALM with solutions.

   Dataverse uses the premium connector, so check the licences.
5. *What do you need before Dataverse can be agent knowledge?* Dataverse search turned on, at most 15 tables per source, good synonyms and a glossary, and a test of what low-privilege users can see.

## 7. Certification mapping

| Exam | Skill area |
|---|---|
| AB-410 | Design and create Dataverse tables, columns and relationships; configure security roles |
| AB-620 | Add Dataverse knowledge; extend agents with Dataverse actions |
| APL-6006 | Use knowledge sources and actions in an agent |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Create and edit tables](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-edit-entities-portal) (2026-08-31)
- [Security roles and privileges](https://learn.microsoft.com/en-us/power-platform/admin/security-roles-privileges) (2025-12-09)
- [Column-level security](https://learn.microsoft.com/en-us/power-platform/admin/field-level-security) (2026-09-21)
- [Add Dataverse knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-dataverse) (2026-06-26)
- [Microsoft Dataverse connector](https://learn.microsoft.com/en-us/connectors/commondataserviceforapps/)
- [Copilot Credits rates](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) (2026-11-24)
