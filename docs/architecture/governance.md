# Governance design

How Fernhollow runs Copilot Studio safely as more teams build agents. This design needs a Power Platform admin for some parts; those parts are marked `needs-admin`.

## 1. Environments

| Environment | Type | Managed | Purpose | Who builds there |
| --- | --- | --- | --- | --- |
| Default | Default | Yes (`needs-admin`) | Personal productivity only. No shared agents. | Everyone |
| `fhw-dev-<name>` | Managed developer | Yes | One per maker. Building and experiments. | The maker |
| `fhw-team` | Sandbox | Yes | Shared build space for the Fernhollow Help team | Makers in the team |
| `fhw-test` | Sandbox | Yes | Testing and evaluation. Managed solutions only. | Nobody (pipeline only) |
| `fhw-prod` | Production | Yes | Live agent. Managed solutions only. | Nobody (pipeline only) |
| `fhw-host` | Production | Not required | Pipelines host | Platform team |

**Rules:**

- **Default routing** (`needs-admin`): turn on environment routing, so new makers land in their own managed developer environment, not the default.
- **Security groups:** each environment is linked to a security group, so only that group can open it.

## 2. Data policies

The exact list is in [data-policy.json](../../src/governance/data-policy.json). `python scripts/check_agents.py policy` tests the agents against it ([module 15](../../modules/15-governance/README.md)).

**Tenant-wide policy (`needs-admin`):**

- **Business group:**
  - Dataverse;
  - Office 365 Users;
  - SharePoint;
  - Approvals;
  - Office 365 Outlook;
  - Microsoft Teams, and the Teams and Microsoft 365 channel;
  - "Microsoft Copilot Studio" (event triggers and evaluation) and "Application Insights in Copilot Studio";
  - the two Fernhollow custom connectors (assets, vendor catalogue).
- **Blocked:**
  - social media connectors, for example X;
  - "Chat without Microsoft Entra ID authentication in Copilot Studio" (no anonymous agents);
  - Facebook and WhatsApp channels.
- **HTTP:** allowed only with endpoint filtering, limited to the Fernhollow Azure Function host.

**Environment policy for `fhw-prod`:**

- Everything that is not in the business group is blocked. So Teams and Microsoft 365 is the only channel, and Direct Line is blocked.
- `fhw-test` has the same policy. Otherwise an agent passes the test and fails in production.

**Later:** add an **advanced connector policy**, an allow-list for certified connectors and MCP servers. It does not cover custom connectors yet, so the classic policy stays (challenge C15.3).

## 3. Managed Environments features used

- **Sharing limits:** in developer environments no editors and at most 5 viewers. In production no editors, because nobody changes an agent there. Viewers come from security groups.
- **Solution checker:** set to **block** on import to test and prod.
- **Usage insights:** weekly digest to the platform team.
- **Pipelines:** required for test and prod.
- **Maker welcome content:** links to this repo's standards.

## 4. ALM

```mermaid
flowchart LR
  dev[fhw-dev-name<br/>unmanaged] -- export, unpack --> git[(GitHub<br/>src/ as source)]
  git -- PR + CI pack --> main[main branch]
  main -- pack managed --> test[fhw-test<br/>managed]
  test -- evaluation passes --> prod[fhw-prod<br/>managed]
```

**Steps:**

1. Makers build in their own environment, then export and unpack to a branch.
2. A pull request runs CI, which packs the solutions and checks labels and secrets.
3. A reviewer approves using [REVIEWING.md](../maintainers/REVIEWING.md).
4. **Deploy to test and prod:** either GitHub Actions ([release.yml](../../.github/workflows/release.yml), federated credentials, not run yet) or in-product Pipelines ([module 14](../../modules/14-alm/README.md)).
5. **Deployment settings files** set environment variables and connection references per stage.
6. **Gate:** the evaluation set must pass in test before prod (see [eval](../../eval/README.md)).

## 5. Ownership and inventory

- Every agent has an owner and a backup owner. Both are in [agents.json](../../src/governance/agents.json), and in the solution description.
- **Monthly inventory review** in the Power Platform admin center (Manage, Inventory):
  - agents with no owner;
  - agents not used for 90 days;
  - agents published to channels outside the policy.
- **Agent 365 and Entra Agent ID:**
  - Every new agent gets an Entra Agent ID automatically.
  - Use the Microsoft 365 admin center agent registry when Agent 365 is licensed.

## 6. Audit and monitoring

- **Purview audit:** Copilot Studio interactions are logged as `CopilotInteraction`. Watch the `JailbreakDetected` and `XPIADetected` flags.
- **Transcripts:**
  - Stored in Dataverse in test and prod, not in developer environments.
  - Kept for 30 days by default. Change the bulk-delete job if policy requires.
  - Only people with the Bot Transcript Viewer role can read them.
- **Application Insights:** each production agent sends telemetry. Alert on error rate and on sudden credit spikes.

## 7. A light Center of Excellence

The CoE Starter Kit is no longer actively maintained. Use the admin center features instead:

| Element | What Fernhollow does |
| --- | --- |
| Standards | This repo's CONTRIBUTING and REVIEWING guides, the ADR template, the security checklist |
| Intake | An idea form, a review every two weeks, then a pilot or "no" |
| Metrics | Agents in use, credits per agent, evaluation pass rate, requests resolved without a human |
| Community | A maker channel in Teams, office hours, demos |

Module 15 builds parts of this design. The challenges ask you to extend it.
