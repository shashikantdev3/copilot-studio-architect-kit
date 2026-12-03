# Governance design

How Fernhollow runs Copilot Studio safely as more teams build agents. This design needs a Power Platform admin for some parts; those parts are marked `needs-admin`.

## 1. Environments

| Environment | Type | Managed | Purpose | Who builds there |
|---|---|---|---|---|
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

**Tenant-wide policy (`needs-admin`):**

- **Business group:**
  - Dataverse;
  - Office 365 Users;
  - SharePoint;
  - Approvals;
  - Microsoft Teams;
  - the Fernhollow custom connector.
- **Blocked:**
  - social media connectors;
  - "Chat without Microsoft Entra ID authentication in Copilot Studio" (no anonymous agents);
  - Facebook and WhatsApp channels.
- **HTTP:** allowed only with endpoint filtering, limited to the Fernhollow Azure Function host.

**Environment policy for `fhw-prod`:**

- Restrict "Microsoft Teams + Microsoft 365 Channel" to be the only channel.
- Block Direct Line channels.

**Later:** consider **advanced connector policies**, an allow-list of certified connectors and MCP servers, once they are GA for Copilot Studio.

## 3. Managed Environments features used

- **Sharing limits:** agents can be shared with security groups only, and editors are limited to the team.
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
4. **Deploy to test and prod:** either GitHub Actions (service principal with federated credentials) or in-product Pipelines.
5. **Deployment settings files** set environment variables and connection references per stage.
6. **Gate:** the evaluation set must pass in test before prod (see [eval](../../eval/README.md)).

## 5. Ownership and inventory

- Every agent has a named owner and a backup owner. Both are recorded in the solution description.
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
|---|---|
| Standards | This repo's CONTRIBUTING and REVIEWING guides, the ADR template, the security checklist |
| Intake | An idea form, a review every two weeks, then a pilot or "no" |
| Metrics | Agents in use, credits per agent, evaluation pass rate, requests resolved without a human |
| Community | A maker channel in Teams, office hours, demos |

Module 15 builds parts of this design. The challenges ask you to extend it.
