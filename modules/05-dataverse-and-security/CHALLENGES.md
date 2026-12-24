# Module 05 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C05.1 Tables and roles in the reference solution

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `architect`

Add the three tables, the four security roles, the two alternate keys and the two column security profiles to `src/solutions/FernhollowCore` from a real export. Then make the sample data loadable by script:

- **Windows:** a `pac data import` file built from `src/data/*.csv`;
- **macOS and Linux:** a Web API script.

**Done when:**

- the tables and roles are in the unpacked source from a real export, and CI packs the solution;
- a clean environment gets the 63 sample rows with one command;
- the setup scripts call it after the Core import.

**Hints:** `pac data` runs on Windows only; see [src/data/README.md](../../src/data/README.md).

## C05.2 A model-driven app for the service desk

- **Cost:** `trial`
- **Difficulty:** starter
- **Level:** `architect`

Build a small model-driven app, **Fernhollow Service Desk**, with views for:

- open requests by urgency;
- requests that need approval;
- assets due for replacement.

Share it with the Service Desk role only.

**Done when:**

- the app is in FernhollowCore;
- screenshots show the three views with the sample data;
- a user with only the Employee role cannot open it.

**Hints:** model-driven apps use the table security you already built.

## C05.3 Does Dataverse knowledge respect security roles?

- **Cost:** `needs-admin`
- **Difficulty:** intermediate
- **Level:** `senior`

The Dataverse knowledge page does not say whether answers are limited to what the chatting user can read. Find out:

1. Add **Request** as knowledge.
2. Ask "show me open requests" as a user with only the Employee role.
3. Ask the same as a user with the Service Desk role.

**Done when:**

- a results table shows what each user saw, with screenshots;
- `docs/architecture/data-model.md`, section 6, is updated with the answer and the date;
- an ADR says whether Fernhollow may use Request as knowledge.

**Hints:** use two test accounts, never a real colleague's account.

## C05.4 Business units for the four regions

- **Cost:** `trial`
- **Difficulty:** advanced
- **Level:** `senior`

Fernhollow's service desk is organized by region: North, Central, Coast and South. Design and build business units so each regional service desk sees only its region's requests, while a central team sees all of them. Decide how a request gets the right business unit when the agent creates it.

**Done when:**

- the business units and role assignments are documented in the data model, with a diagram;
- a test shows a North service desk user cannot see a Coast request;
- an ADR compares business units with an alternative (for example teams or a region column with views) and says why you chose one.

**Hints:** [Security roles and privileges](https://learn.microsoft.com/en-us/power-platform/admin/security-roles-privileges): Business Unit and Parent: Child Business Unit access levels.

## C05.5 A data standard for agents across a programme

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `principal`

Many teams will build agents that read and write Dataverse. Write a one-page **agent data standard**. It covers:

- which identity agent flows write with, and how its role is reviewed;
- when a table may be agent knowledge, and the test it must pass first (see C05.3);
- naming and ownership rules for tables;
- how secured columns and personal data are handled;
- who approves a new table in a shared environment.

**Done when:**

- `docs/architecture/agent-data-standard.md` exists, one page, each rule with its reason;
- the standard links to the tool standard from C04.5 if it exists;
- every licensing claim links to learn.microsoft.com with a date.

**Hints:** [Column-level security](https://learn.microsoft.com/en-us/power-platform/admin/field-level-security); [Add Dataverse knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-dataverse).
