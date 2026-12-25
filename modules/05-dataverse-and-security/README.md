# 05. Dataverse data model and security

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `trial` `needs-licence` `needs-admin` | 3 h | AB-410, AB-620 | 4 |

**What you will be able to do:**

- design Dataverse tables, columns and relationships for an agent, and choose the table ownership;
- design security roles and column security so people see only what they should;
- move the module 04 request flow from a SharePoint list to Dataverse;
- use a Dataverse table as knowledge, and know its limits.

**Before you start:**

- [Module 04](../04-tools/README.md): the **Create Fernhollow request** agent flow works.
- **An environment with Dataverse:** a trial environment, a managed developer environment, or a sandbox in an existing team or enterprise environment.
- **System Administrator in that environment.** In your own trial or developer environment you normally have it. In a shared one, ask its admin to do task 2 step 5, task 3, and task 4. System Customizer is not enough: security roles and column security need System Administrator ([roles](https://learn.microsoft.com/en-us/power-platform/admin/create-edit-security-role), [column security](https://learn.microsoft.com/en-us/power-platform/admin/field-level-security)).
- `fhw_ApprovalLimitEur` is back at **500** after module 04.
- **No environment yet?** Do task 1 and read the rest. The [data model](../../docs/architecture/data-model.md) is the reference answer.

## 1. The idea in plain words

**Why Dataverse:**

- In module 04 the requests went into a SharePoint list. That was quick, but a list has weak types, no real relationships and coarse security.
- **Dataverse** (Common Data Service, or CDS, until November 2020) is the database behind Power Platform. It gives you:
  - typed columns;
  - relationships (a request is *about* an asset);
  - **security roles** that control who can create, read, change or delete each row.

**What changes for Fernhollow:**

- requests, assets and vendors become three tables;
- employees see their own requests, and cannot change them;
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
- Set the requester from the signed-in user, so people only act for themselves.
- Assign the new row to the requester, so "own rows" works in apps.

[Module 09](../09-identity/README.md) goes deeper into identity.

### Dataverse as knowledge

From [Add Dataverse knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-dataverse) (2026-06-26):

- **Tables:** up to 15 tables per knowledge source.
- **Dataverse search:** the agent must use it. An admin turns it on for the environment.
- **Synonyms and glossary:** add them so "harness" finds "fall-protection equipment".
- **Not confirmed:** whether answers respect the chatting user's security roles. The page does not say. Test it before you put sensitive tables behind an agent (challenge C05.3).

### Licensing and cost

| Item | What the docs say |
| --- | --- |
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

**Cost:** `trial` `needs-admin` · **Time:** 40 min

1. Open the **FernhollowCore** solution in Power Apps (make.powerapps.com, **Solutions**).
2. **New**, **Table**: create **Vendor** and **Asset** with **Organization** ownership, then **Request** with **User or team** ownership. Use the columns in the data model. Set the business key as each table's primary column. Create **Request number** as plain text for now. Give Status the default choice **New**.
3. Add an **alternate key** on Vendor (Vendor code) and on Asset (Asset tag): open the table, **Keys**, **New key**. Wait until the key is active. Task 3 needs both.
4. On Request, add lookups to Asset and to Vendor.
5. Make **Internal note** and **Triage note** on Request secured columns (column security on). Both are multiple lines of text.

**Verify:**

- Each table shows the `fhw_` prefix.
- Request has two lookups.
- Vendor and Asset each show one active key.
- The solution lists three tables.

### Task 3: Load the sample data

**Cost:** `trial` `needs-admin` · **Time:** 20 min

1. Load [vendors.csv](../../src/data/vendors.csv), then [assets.csv](../../src/data/assets.csv), then [requests.csv](../../src/data/requests.csv). For each table, use its **Import** menu and **Import data**. The order matters: Request looks up the other two.
2. For Request, map **Asset tag** and **Vendor code** to the entries that show the lookup and its key, for example **Asset.Asset tag**. If you do not see them, the alternate key from task 2 is missing or not active yet.
3. If a choice or yes/no column fails, change that column in the import's Power Query step to the value Dataverse expects, and note what you did. How each type maps is **not confirmed** in this course yet (see [verification](../../docs/verification.md), item 29).
4. Now change **Request number** to **Autonumber**: string prefix `REQ`, at least 4 digits, seed 1000 ([Autonumber columns](https://learn.microsoft.com/en-us/power-apps/maker/data-platform/autonumber-fields), 2023-03-13). The seed does not travel with the solution, so set it again in every environment.

**Verify:**

- 14 vendors, 34 assets and 15 requests.
- REQ-0012 shows Vendor V-006, and REQ-0014 shows Asset FHW-112958. The lookups work.
- REQ-0003 shows Vendor V-005 and Status **Needs approval**.

### Task 4: Security roles

**Cost:** `trial` `needs-admin` · **Time:** 35 min

1. In the Power Platform admin center, open your environment, **Settings**, **Users + permissions**, **Security roles**.
2. Create **Fernhollow Employee**, **Fernhollow Service Desk**, **Fernhollow Procurement** and **Fernhollow Agent Service** with the privileges in [security-roles.csv](../../src/data/security-roles.csv) (the [data model](../../docs/architecture/data-model.md) explains them). Do not skip **Append** and **Append to**: without them the flow cannot set the lookups. Add each to the FernhollowCore solution.
3. Create two column security profiles from the data model, section 3:
   - **Fernhollow Service Desk notes**: Read and Update on Internal note, Read on Triage note;
   - **Fernhollow Agent notes**: Update on both, for the identity your flow uses. Module 06 needs it.
4. If you have a second test user, give them only Basic User and Fernhollow Employee. The people in [people.csv](../../src/data/people.csv) show a full example; their addresses do not exist.
5. Assign **REQ-0009** to that test user (open the row, **Assign**). All sample rows belong to the person who imported them, so without this step the test user sees nothing. REQ-0009 has an internal note, so it also tests column security.

**Verify:**

- With a second user: they see REQ-0009 and no other request. Its internal note is hidden, and they cannot change its Status.
- Without one: a screenshot of each role's Request row shows the levels from the data model.

### Task 5: Write the requests to Dataverse

**Cost:** `trial` · **Time:** 30 min

1. Open the **Create Fernhollow request** agent flow from module 04.
2. Replace the SharePoint "Create item" with the Dataverse **Add a new row** action on Request.
3. Add two inputs to the flow's trigger and to the **Raise a request** topic:
   - `VendorCode` (text, optional): ask for it only when Category is Procurement, and accept "I don't know";
   - `RequesterEmail` (text): in the topic, set it to `System.User.Email`. Never ask for it and never let AI fill it, or a user could raise requests for someone else.
4. Set **Title** from the first 100 characters of Description and **Requested by** from `RequesterEmail`. Look up the asset by Asset tag, and the vendor by Vendor code, when given.
5. Keep the approval-limit rule. Respond to the agent with the request number and the status.

**Verify:**

- A new request from the test pane appears in the Request table with the right lookups.
- A 2,400 EUR Procurement request gets **Needs approval**.

### Task 6: Give the requester their own row

**Cost:** `trial` · **Time:** 20 min

1. Open the row created in task 5 and look at its **Owner**.
2. Compare it with the requester and with the flow's connection. The Employee role shows **own rows** only, so a requester who is not the owner sees nothing in an app.
3. **Recommended design:** in the flow, find the requester in the **Users** table by email, then set the row's **Owner** to that user. The Fernhollow Agent Service role has **Assign** for this.
4. If no user is found, leave the owner as it is. The request still works, and **Requested by** still says who asked.

**Verify:**

- A new request from the test pane is owned by the requester.
- Your design file says who owned the row before the change, and what the requester sees when no user is found.

The other option is to leave the flow as the owner and show requests only through the agent. Then employees need no Request role at all. Record your choice in an ADR.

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
- the two column security profiles;
- the two alternate keys.

**Verify:**

- No environment URL, user ID or email of a real person is in the diff. Run `python scripts/check_repo.py`.
- The tables are in **FernhollowCore**, not in FernhollowAgents ([ADR 0005](../../docs/architecture/adr/0005-two-solutions-and-source-format.md)).

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Every privilege at Organization level | Everyone sees every request | Start from the narrowest level that works |
| Wrong table ownership | You cannot give "own rows only" access, and it cannot be changed later | Decide ownership in the design, before you create the table |
| Requester stored only as the row owner | The owner starts as the flow's identity, not the person | A separate Requested by column, then assign the row |
| Employees can write their own requests | They can set Status to Approved themselves | Read only for employees; the flow writes |
| Trusting column security against admins | Admins still see the data | Keep truly secret data out of Dataverse, or out of admins' reach by process |
| Turning on Dataverse knowledge for a sensitive table without testing | Answers may show data the user should not see | Test with a low-privilege user first (C05.3) |
| Tables created in the default solution | They are missing from the export | Always create inside FernhollowCore |

## 6. Interview questions

1. *User-owned or organization-owned table?* User or team when rows belong to people and access depends on that. Organization for reference data that everyone reads and a few people change. It cannot be changed later.
2. *How do you make sure an employee sees only their own requests through the agent and in apps?* User-level read in their role. The flow writes with its own service identity, stores the requester in a column and assigns the row to them. Employees cannot write, or they could approve their own request. The topic only acts for the signed-in user. Test with a low-privilege user.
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
| --- | --- |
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
