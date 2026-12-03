# 16. Architecture practice (planned)

> **Status: Planned.** This page is an outline, not a module yet. Nothing here is tested. It is published so you can see where the course goes, and so contributors can propose content. Open a **New task or module** issue before you write any of it.

| Cost | Time | Certification | Suggested week |
|---|---|---|---|
| `free-tier` | 4 h core, plus about 6 h for the principal extension | AB-100 | 12 to 13 |

## Core module (all levels)

The original scope from the learning path:

- a licensing and Copilot Credit estimate for Fernhollow Help, from the [cost model](../../docs/architecture/cost-model.md);
- choosing the harness: standard, Microsoft Copilot, or Customer Conversation;
- running a design review with the [capstone rubric](../../docs/capstone.md#2-the-design-review-rubric);
- interview scenarios from [interview prep](../../docs/interview-prep.md).

## Principal extension (planned outline)

This extension builds on module 15 (Governance). Module 15 governs one area. This extension scales that to a **tenant-wide agent programme**. It is the main evidence for the [principal level](../../docs/role-levels.md#principal-ai-architect).

Every licensing, credit and preview claim in this extension will link to learn.microsoft.com with a date when it is written. Until then, treat this outline as a plan only.

### P1. Agent portfolio governance across a tenant

- **Inventory:** every agent, owner, environment, channel, tool and knowledge source. Sources: the Power Platform admin center inventory and Agent 365, to be checked for current features.
- **Lifecycle states:** proposed, in development, in production, deprecated, retired, each with entry and exit criteria.
- **Ownership rules:**
  - every production agent has two named owners;
  - orphaned agents are found and handled on a schedule.
- **Portfolio review:** a monthly review with credit use, quality, incidents and value per agent.
- **Deliverable:** a portfolio register template and a review agenda.

### P2. Environment strategy at scale

- Environment groups and rules, environment routing for makers, and Managed Environments settings per group.
- **Data policies:**
  - the default environment;
  - developer environments;
  - production;
  - advanced connector policies for MCP servers and certified connectors.
- **The cost of environments:** storage capacity, Managed Environments licensing rule, and who pays.
- **Deliverable:** an environment strategy diagram and a policy table for a fictional programme of 6 business areas.

### P3. Licensing and Copilot Credit strategy

- **Payment models:** prepaid packs versus pay-as-you-go billing policies, and a mix of both.
- **Allocation:** per environment, plus per-agent limits.
- **Who pays when:** Microsoft 365 Copilot-licensed users versus users without that licence.
- **Forecasting:** a 12-month credit forecast, built from the drivers: conversations, tool calls, flow actions and autonomous runs.
- **Catching a runaway agent:** alerts, limits and a weekly report, before the bill arrives.
- **Deliverable:** a forecast spreadsheet model (as a CSV in the repo) with the assumptions written down.

### P4. Center of Excellence operating model

- **Roles:**
  - platform owner;
  - agent owners;
  - makers;
  - reviewers;
  - security and data protection.
- **Intake:** a use-case request, triage, then a platform choice (P5).
- **Standards:** tool standard (challenge C04.5), naming, ALM, evaluation thresholds.
- **Enablement:** this course as the maker path, office hours, a showcase.
- **Metrics:**
  - agents in production;
  - credits per resolved request;
  - eval pass rate;
  - time from idea to production.
- **Deliverable:** a RACI table and a one-page CoE charter.

### P5. Build versus buy across a programme

- **One decision framework, per use case:**
  - Copilot Studio;
  - a declarative agent in Microsoft 365 Copilot;
  - pro-code on Azure (the sibling `azure-ai-architect-kit`);
  - a fusion of these.
- **Criteria:**
  - users and their licences;
  - channels;
  - process versus reasoning;
  - control over retrieval and evaluation;
  - team skills;
  - ALM;
  - cost at scale;
  - vendor features in preview.
- **Portfolio view:** a programme of 15 use cases placed on the framework, with the result explained.
- **Deliverable:** a decision tree and a programme-level ADR. This extends [ADR 0002](../../docs/architecture/adr/0002-copilot-studio-vs-declarative-vs-pro-code.md).

### P6. A strategy paper for executives

- **Structure:**
  - the business problem;
  - the outcomes and how they are measured;
  - the platform choices in one paragraph each;
  - risks and controls;
  - the 12-month cost;
  - what is asked of the executives.
- **Length:** at most 3 pages, plus a one-page summary.
- **Deliverable:** a template and a worked Fernhollow example, reviewed with the capstone rubric (criteria 10 and 11).

### Planned challenges

These are not written yet. Each will have Cost, Difficulty, Level `principal` and a "Done when".

- a 90-day plan for an inherited tenant (see interview Scenario 5);
- a credit forecast with a sensitivity table;
- a CoE charter reviewed by a peer;
- an executive strategy paper with a recorded 5-minute pitch.
