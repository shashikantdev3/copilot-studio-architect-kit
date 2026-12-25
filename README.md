# Copilot Studio Architect Kit

**A hands-on path from your first agent to a governed multi-agent solution on Power Platform and Azure.**

[![CI](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/workflows/ci.yml)
[![Docs](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/workflows/docs.yml/badge.svg)](https://shashikantdev3.github.io/copilot-studio-architect-kit/)
[![Real environment proof](https://img.shields.io/badge/real%20environment%20proof-not%20yet%20run-lightgrey)](docs/verification.md)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

> Community project, not affiliated with or endorsed by Microsoft.

This repo is two things at once:

1. **A reference solution.** It is a governed Copilot Studio solution for a made-up company, Fernhollow Wind Services. It comes with architecture docs, decision records, a threat model, a cost model and an evaluation set. A script imports it into your own environment. That import has not been proven in a real environment yet (see [what is proven](docs/verification.md)).
2. **A course.** There are 17 modules, from your first agent to multi-agent, MCP, Microsoft 365 Copilot, Azure fusion, ALM and governance. Each module starts with the idea in plain English. The architect depth is in sections that you can skip on a first read. Each one ends with **challenges**: open-ended features you build in your fork and send back as a pull request.

It is written for:

- engineers who want to become **AI engineers or architects on Copilot Studio and Power Platform**;
- technical leaders who know IT well, do not build in Power Platform every day, and want to explain and judge these solutions;
- anyone preparing for AB-620, AB-100 or the Copilot Studio Applied Skills.

The sibling repo **azure-ai-architect-kit** covers the pro-code side (Microsoft Foundry, RAG, Agent Framework, MCP on Azure). Module 11 here and module 16 there connect the two.

**New here?** Start with [module 00](modules/00-setup/README.md) and go in order. Met a product name that you do not know? See [old names and new names](docs/names-old-and-new.md).

**Just want to look around, with no account?** These need only Python and take a little over an hour together: [module 07](modules/07-mcp-tools/README.md) task 1, [module 12](modules/12-quality-and-observability/README.md) task 1 and [module 13](modules/13-responsible-ai-and-security/README.md) task 1.

---

## What you get

- **"Fernhollow Help"**, an employee service agent for IT, HR and procurement requests. It starts as one agent that answers from documents. In the modules you add tools, approvals, more agents and governance.
- **Solutions in `src/` as readable source.** Every change shows up as a clean diff in a pull request.
- **One script** (`scripts/setup.ps1` or `scripts/setup.sh`) that signs in with the Power Platform CLI, imports the solutions into your environment and prints the steps that still need the UI.
- **`azd up`** for the Azure parts: an asset lookup API (Azure Functions) and a policy search index (Azure AI Search).
- **Architect material** in [docs/architecture](docs/architecture/README.md): context and container diagrams, ADRs, governance design, licensing and cost model, threat model.
- **Honest verification.** CI checks everything that can be checked without a tenant. [docs/verification.md](docs/verification.md) lists what has been proven in a real environment, and when.

```mermaid
flowchart LR
  user([Employee]) --> teams[Teams / Microsoft 365 Copilot / test pane]
  teams --> agent[Fernhollow Help agent<br/>Copilot Studio]
  agent --> knowledge[(Policy knowledge<br/>files, SharePoint, AI Search)]
  agent --> flows[Agent flows<br/>approvals]
  agent --> dv[(Dataverse<br/>requests, assets)]
  agent --> api[Asset lookup API<br/>Azure Functions]
  agent --> mcp[MCP tools]
  agent --> child[IT / HR / Procurement agents]
```

---

## Choose your setup

Use whatever access you have. The kit is not tied to one licence or funding model:

- you point it at **your own** environment and **your own** Azure resources through settings, never hard-coded values;
- cost safety is the default, not a limit, so if you have licences or a bigger budget, turn on the premium options.

There is **no fully free path** for Copilot Studio itself today. Details and sources are in [COSTS-AND-LICENCES.md](COSTS-AND-LICENCES.md).

### Power Platform and Copilot Studio

| Path | What you need | Cost | Modules it supports |
| --- | --- | --- | --- |
| **Local only** (no tenant yet) | Git, Python 3.12 or later, optional .NET SDK 10 and `pac`, optional Azure Functions Core Tools | 0 | Read every module. Locally you can: edit, review and **pack** solution source (`pac solution pack` works offline); run the asset API and its tests; run the repo checks, the docs site and the eval set design; take module 16 and all `free-tier` challenges. From module 07 on, the first tasks run on your laptop: the MCP server, the identity lab, the search lab, the evaluation report, the agent check, the settings check and the cost calculator. |
| **Copilot Studio trial** | An organizational (Microsoft Entra ID) account, self sign-up allowed | 0 during the trial | 01 to 03 in the test pane. You cannot publish. |
| **Trial environment** | A Power Apps or Power Automate trial licence | 0 for 30 days (one 30-day extension) | 00 to 06 while the trial lasts |
| **Managed developer environment** (Developer Plan) | Environment routing turned on, or an admin who creates it; premium licence to run flows | Licence per user | 00 to 08, 11, 12; parts of 14 |
| **An existing team or enterprise environment** (shared sandbox, managed) | Environment Maker or System Customizer role | Already paid by its owner | All modules; steps marked `needs-admin` need that environment's admin |
| **Pay-as-you-go billing** | A billing policy linking the environment to an Azure subscription | Pay per Copilot Credit used | Removes credit caps; needed to publish beyond prepaid capacity |
| **Full licences** (Copilot Studio, Microsoft 365 Copilot) | Licences assigned to you | Per user per month | Everything, including the Microsoft 365 Copilot channel and tenant graph grounding |

### Azure

| Path | What you need | Cost | How to point the kit at it |
| --- | --- | --- | --- |
| **No Azure** | Nothing | 0 | Skip `azd`; run the asset API locally (`func start` in `src/azure/asset_api`) |
| **New or free subscription** | An Azure account | About 0 with `DEPLOYMENT_PROFILE=free` | `azd up` |
| **An existing team or enterprise subscription** | Contributor and RBAC Administrator on a resource group or subscription | Pay-as-you-go | `azd env set DEPLOYMENT_PROFILE payg`, then `azd up` |
| **Existing Azure resources** | An AI Search service and/or a Foundry endpoint you already use | What you already pay | `azd env set AZURE_EXISTING_SEARCH_ENDPOINT https://...` and/or `AZURE_EXISTING_FOUNDRY_ENDPOINT https://...`; the kit uses them instead of creating new ones |
| **Bigger budget** | As above | Your choice | `AZURE_SEARCH_SKU=basic` or `standard`, `AZURE_CHAT_MODEL`, `AZURE_CHAT_MODEL_CAPACITY` |

The Copilot Studio side reads Azure endpoints from environment variables (`fhw_AssetApiBaseUrl` and others) through `deployment-settings.json`. The setup script fills them from `azd` when it can, and you can always set your own.

### Labels

Every task and challenge has a label:

| Label | Meaning |
| --- | --- |
| `free-tier` | No licence and no spend beyond a free tier |
| `trial` | Works on a Copilot Studio or Power Platform trial |
| `payg` | Uses pay-as-you-go Azure or Copilot Credits |
| `needs-licence` | Needs a paid licence (premium Power Platform, Copilot Studio or Microsoft 365 Copilot) |
| `needs-admin` | Needs a Power Platform, Entra or Teams admin |

Challenges also have a **Level**: `architect`, `senior` or `principal`. See [Role levels](docs/role-levels.md) for what each level decides, the evidence that proves it and what interviews probe. The [capstone](docs/capstone.md) has one tier per level.

---

## Learning path

| # | Module | Topics | Cost | Time | Certification |
| --- | --- | --- | --- | --- | --- |
| 00 | [Setup, licences and cost safety](modules/00-setup/README.md) | environments, licences, `pac`, setup script, `azd up` | `trial` `needs-licence` | 2 h | AB-620 |
| 01 | [First agent](modules/01-first-agent/README.md) | instructions, model choice, generative orchestration, harnesses | `trial` | 2 h | AB-620, APL-6006 |
| 02 | [Knowledge grounding and RAG](modules/02-knowledge-grounding/README.md) | files, websites, SharePoint, Dataverse, Azure AI Search, RAG concepts | `trial` | 3 h | AB-620, APL-6006 |
| 03 | [Topics, variables and prompt engineering](modules/03-topics-and-prompts/README.md) | topics, Power Fx, prompt tool, content moderation | `trial` | 3 h | AB-620 |
| 04 | [Tools](modules/04-tools/README.md) | connectors, agent flows, REST API tool, custom connector to an Azure Function | `needs-licence` | 4 h | AB-620, AB-410 |
| 05 | [Dataverse data model and security](modules/05-dataverse-and-security/README.md) | tables, relationships, security roles, column security, Dataverse knowledge | `trial` `needs-licence` `needs-admin` | 3 h | AB-410, AB-620 |
| 06 | [Automation and human in the loop](modules/06-automation-and-human-in-the-loop/README.md) | approvals, request for information, autonomous agents, event triggers | `trial` `needs-licence` | 4 h | AB-620 |
| 07 | [MCP tools](modules/07-mcp-tools/README.md) | what MCP is, a small server you can run at home, sign-in, tool descriptions | `free-tier` `needs-licence` `needs-admin` | 3 h | AB-620 |
| 08 | [Multi-agent](modules/08-multi-agent/README.md) | child agents, connected agents, A2A, routing tests | `free-tier` `needs-licence` | 4 h | AB-620, AB-100 |
| 09 | [Identity](modules/09-identity/README.md) | who is asking, whose rights are used, on-behalf-of, Entra Agent ID | `free-tier` `needs-licence` `needs-admin` | 3 h | AB-100 |
| 10 | [Microsoft 365 Copilot](modules/10-microsoft-365-copilot/README.md) | declarative agents, Agents Toolkit, Teams channel, Copilot connectors | `free-tier` `needs-licence` `needs-admin` | 4 h | AB-620 |
| 11 | [Fusion with Azure](modules/11-fusion-with-azure/README.md) | keyword, vector and hybrid search, Azure AI Search knowledge, Foundry models and agents | `free-tier` `needs-licence` `payg` | 4 h | AB-100 |
| 12 | [Quality and observability](modules/12-quality-and-observability/README.md) | test sets, evaluation, a release rule, analytics, Application Insights | `free-tier` `needs-licence` | 3 h | AB-620 |
| 13 | [Responsible AI and security](modules/13-responsible-ai-and-security/README.md) | prompt injection, dangerous tool combinations, transcripts, Purview, the EU AI Act | `free-tier` `needs-licence` `needs-admin` | 3 h | AB-100 |
| 14 | [ALM](modules/14-alm/README.md) | solutions, settings for each environment, Pipelines, GitHub Actions, rollback | `free-tier` `trial` `needs-licence` `needs-admin` | 4 h | AB-620, AB-100 |
| 15 | [Governance](modules/15-governance/README.md) | data policies, Managed Environments, inventory, Agent 365, who decides | `free-tier` `needs-admin` | 3 h | AB-100 |
| 16 | [Architecture practice](modules/16-architecture-practice/README.md) | cost estimate, harness choice, design review, explaining it to a manager | `free-tier` | 4 h, plus 6 h optional | AB-100 |

**Not in this course:** Power Apps, Power Pages, desktop flows, Power BI and voice. The [platform map](docs/platform-map.md) says in one page what they do and when they are the better answer.

Want to help? See [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Quick start

You need:

- an organizational (Microsoft Entra ID) account;
- an existing **managed developer environment or sandbox** (unmanaged developer environments are retired);
- the tools from [module 00, task 3](modules/00-setup/README.md#task-3-install-the-tools): Git, PowerShell 7, .NET SDK 10 and the Power Platform CLI (`pac`). For Azure, add `azd` and Python. The page says why you need each one and which version is safe.

**1. Clone your fork.**

```powershell
git clone https://github.com/<you>/copilot-studio-architect-kit.git
cd copilot-studio-architect-kit
```

**2. Import the solutions into your environment.**

```powershell
./scripts/setup.ps1 -EnvironmentUrl https://yourorg.crm.dynamics.com
```

On macOS or Linux, run the bash script instead:

```bash
./scripts/setup.sh --environment-url https://yourorg.crm.dynamics.com
```

**3. Do the manual steps the script prints.** These include uploading the knowledge files, creating connections and publishing. Then chat with **Fernhollow Help** in Copilot Studio.

**4. Optional: deploy the Azure parts.**

```powershell
azd auth login
azd env new fhw-dev
azd env set DEPLOYMENT_PROFILE free
azd up
```

Use `payg` instead of `free` for the paid services.

**When you are done, remove everything.**

```powershell
./scripts/teardown.ps1 -EnvironmentUrl https://yourorg.crm.dynamics.com
azd down --force --purge
```

Full details are in [module 00](modules/00-setup/README.md).

---

## How the course works

1. Read a module, do its tasks, and check your work with its "verify" steps.
2. Pick a challenge from the module's `CHALLENGES.md` and open a "Claim a challenge" issue.
3. Build it in your own environment.
4. Export and unpack your solution with `pac`, then send a pull request. The maintainer reviews it like a real design review.

Good merged PRs are real, reviewed work you can point to in an interview.

---

## Certification mapping

| Certification | Status (Dec 2026) | Modules |
| --- | --- | --- |
| AB-620 AI Agent Builder Associate | Live, updated to the Microsoft Copilot harness on 18 Dec 2026 | 00 to 08, 10, 12, 14 |
| AB-410 Intelligent Applications Builder Associate | Live | 04, 05 |
| AB-100 Agentic AI Business Solutions Architect Expert | Live | 08, 09, 11, 13 to 16 |
| APL-6006 Applied Skill: Build an agent in Microsoft Copilot Studio | Live | 01, 02, 04, 06 |
| PL-200, PL-600 | Retired in 2026 | |

Sources and dates are in [docs/research-notes.md](docs/research-notes.md).

---

## Repo map

```text
src/solutions/      Power Platform solutions as source (packed by CI and by setup)
src/knowledge/      Fernhollow policy documents (knowledge files)
src/connectors/     custom connector definitions
src/data/           sample Dataverse rows, people, approval bands and role privileges
src/azure/          Azure Functions code (asset lookup API and MCP server)
src/m365/           a declarative agent for Microsoft 365 Copilot
src/governance/     agent register, data policy, cost assumptions, a sample inventory
infra/              Bicep for azd (profiles: free, payg)
eval/               test questions, routing questions, release thresholds and results
scripts/            setup, teardown, repo checks and the small labs of modules 07 to 16
modules/            the course
docs/               architecture, names, platform map, glossary, interview prep, verification
```

---

## Cost and safety disclaimer

- **Spend.** You are responsible for anything you create or spend in your tenant and Azure subscription. Run teardown when you finish.
- **Prices.** Prices and limits change. Check the linked Microsoft pages before you rely on a number.
- **Sample data.** Fernhollow Wind Services is fictional. All of its data is made up.

## Licence

MIT. See [LICENSE](LICENSE).

Community project, not affiliated with or endorsed by Microsoft. Microsoft, Copilot Studio, Power Platform, Azure and related names are trademarks of the Microsoft group of companies.
