# Reference architecture: Fernhollow Help

This page describes the reference solution the way an architect would present it in a design review. It covers the business problem, the context, the containers, the main flows, and the decisions behind them.

> Fernhollow Wind Services is a fictional company. All names and data are made up.

## 1. The business problem

Fernhollow Wind Services maintains onshore wind farms. It has about 1,800 employees:

- most are field technicians who work from vans and turbine sites;
- the rest work in four regional offices.

**Three internal service teams are overloaded with simple requests:**

| Team | Typical request | Today |
| --- | --- | --- |
| IT service desk | "My tablet will not sync", "I need access to the work-order app" | Email and phone, 2-day average reply |
| HR | "How many leave days do I have?", "What is the overtime rule for night call-outs?" | Email, answers vary by person |
| Procurement | "I need a new torque wrench", "Is this supplier approved?" | Paper forms, no tracking |

**Goal:** one agent that employees reach from Teams or Microsoft 365 Copilot. It should:

- answer policy questions with sources;
- take requests;
- check assets;
- start approvals.

It must also:

- be governed: known owners, data policies, ALM, audit;
- cost less per request than a human reply.

**Success measures** (used in [eval](../../eval/README.md) and [module 12](../../modules/12-quality-and-observability/README.md)):

- at least 85% of policy questions answered correctly, with a source;
- 0 answers that invent a policy;
- requests created with all required fields in at least 95% of cases.

## 2. Context

```mermaid
flowchart TB
  emp([Employee<br/>office or field])
  mgr([Line manager<br/>approver])
  admin([Platform team<br/>Power Platform admin])
  subgraph fh[Fernhollow Microsoft 365 tenant]
    help[Fernhollow Help<br/>agent solution]
  end
  m365[Microsoft 365<br/>Teams, Copilot, SharePoint]
  azure[Azure subscription<br/>Functions, AI Search, Foundry]
  pro[Ask Fernhollow RAG API and<br/>work-order MCP server<br/>pro-code sibling repo]
  emp -- asks, requests --> help
  mgr -- approves --> help
  admin -- governs --> help
  help -- channels, knowledge --> m365
  help -- tools, knowledge --> azure
  help -. module 11 .-> pro
```

## 3. Containers

```mermaid
flowchart LR
  subgraph channels[Channels]
    teams[Teams and<br/>Microsoft 365 Copilot]
    test[Copilot Studio test pane]
  end
  subgraph pp[Power Platform environment, managed]
    orch[Fernhollow Help<br/>orchestrator agent]
    it[IT desk<br/>child agent]
    hr[HR desk<br/>child agent]
    proc[Procurement<br/>connected agent]
    topics[Topics<br/>greeting, raise a request, escalate]
    flows[Agent flows<br/>create request, approval]
    dv[(Dataverse<br/>Request, Asset, Vendor)]
    know[(Knowledge<br/>policy files)]
    envvars[Environment variables<br/>and connection references]
  end
  subgraph az[Azure, deployed with azd]
    func[Asset lookup API and<br/>vendor MCP server<br/>Azure Functions]
    search[(Azure AI Search<br/>policy index)]
    appi[Application Insights]
  end
  teams --> orch
  test --> orch
  orch --> topics
  orch --> it & hr & proc
  orch --> know
  it --> func
  proc --> flows
  proc -- MCP --> func
  flows --> dv
  orch --> search
  orch -. telemetry .-> appi
  envvars -. config .-> flows
```

**When each part appears:**

- **First build:**
  - the orchestrator agent with instructions and topics;
  - policy files as knowledge;
  - environment variables;
  - the Azure Function and search index.
- **Later modules:** Dataverse tables (05), agent flows (04, 06), the vendor MCP server (07), the HR and IT child agents and the connected Procurement agent (08), and Application Insights (12).

**Why Procurement is connected and not a child:** another team owns it, and buyers will use it directly. See [module 08](../../modules/08-multi-agent/README.md).

## 4. Main flows

**Policy question (module 02):**

1. The employee asks "How many days of leave can I carry over?"
2. Generative orchestration picks knowledge.
3. The agent answers with a citation to `hr-leave-policy.md`.

**Raise an IT request (modules 03, 04, 05):**

1. The "Raise a request" topic collects category, description and urgency.
2. An agent flow writes a Request row in Dataverse.
3. The agent replies with the request number.

**Purchase over the approval limit (module 06):**

1. The procurement agent checks the vendor (Dataverse) and the amount.
2. Above the limit in the `fhw_ApprovalLimitEur` environment variable, a flow asks the Procurement approvers. The full path from the policy (line manager, Procurement, Regional Director, Finance Director) is in the [data model](data-model.md#5-approvals-who-decides) and is built in challenge C06.3.
3. The requester is told the outcome.

**Asset check (module 04):**

1. "Is my tablet still under warranty?"
2. The custom connector calls the asset lookup API with the asset tag.
3. The agent answers from the result.

## 5. Quality attributes

| Attribute | How the design meets it | Where |
| --- | --- | --- |
| Security | End-user auth for Teams, least-privilege roles, no secrets in source, data policies | [threat-model.md](threat-model.md), [module 09](../../modules/09-identity/README.md) |
| Governance | Managed Environments, ALM through solutions, inventory, audit | [governance.md](governance.md), modules 14 and 15 |
| Cost | Knowledge answers first (2 credits), tools only when needed, per-agent credit limits | [cost-model.md](cost-model.md) |
| Quality | Test set with pass thresholds, recorded results | [eval](../../eval/README.md), module 12 |
| Portability | Environment variables and connection references; nothing tied to one environment | [ADR 0006](adr/0006-config-through-env-vars-and-connection-refs.md) |

## 6. Decisions

See [adr/README.md](adr/README.md) for the list.
