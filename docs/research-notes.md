# Research notes (low-code track)

**Checked:** 3 December 2026, on learn.microsoft.com and official Microsoft pages. Modules 07 to 16 were researched later, on 24 and 25 December 2026. Their sources and page dates are at the end of each module, and are not repeated here.
**Page dates:** each link shows the date on that page (`ms.date`, and the "updated" date in brackets when it is different).
**Rule:** if we could not confirm something, it says **NOT CONFIRMED**. Do not treat those lines as facts.

Products, names and limits change fast. If you find something here that is out of date, please open an issue or a PR with the new link and date.

---

## 1. The short version: free vs paid, honestly

There is **no fully free path** for Copilot Studio today. Here is what each kind of learner can really do.

| You have | What you can do | What you cannot do |
| --- | --- | --- |
| **Only a personal Microsoft account** (outlook.com, gmail) | Read the docs. Do the Azure parts with an Azure free account (200 USD credit for 30 days). | Copilot Studio trial and the Power Apps Developer Plan both reject personal accounts. No Power Platform admin center. |
| **An organizational (Entra ID) account, no special licence** | Start a Copilot Studio trial (if your admin allows self sign-up). Build and test agents in the test pane. Use standard connectors. Maybe start a 30-day trial environment. | Publish an agent to any channel. Use premium or custom connectors in flows. Create a production or developer environment yourself. Guest accounts get nothing. |
| **A premium licence plus a managed environment in a team or enterprise tenant** | Everything in this repo: build, run, publish, premium and custom connectors, Dataverse, pipelines. | Runtime still uses Copilot Credits from a tenant pack or pay-as-you-go. Org-wide publishing still needs an admin to approve. |

**What this means for the repo:**

- Most learners will use an existing team or enterprise tenant, where an admin gives them a **managed developer environment** or a **shared sandbox**. Local-only work is possible for parts of the course (see the README).
- Every task carries a cost label, so nobody is surprised.
- The Azure parts (fusion modules) have a cheap path, but no truly free model path on Azure (see section 7).

---

## 2. Practice environments

### 2.1 Unmanaged developer environments are retired

Source: [Important changes coming](https://learn.microsoft.com/en-us/power-platform/important-changes-coming) (2026-11-23)

- No new **unmanaged** developer environments since **15 Nov 2026**.
- Existing ones are **suspended from 15 Dec 2026**. Apps, flows, agents, Power Pages sites and data become unavailable.
- **Deletion starts 15 Jan 2027.**
- Since 15 Nov 2026, signing up for the Developer Plan **no longer creates** a developer environment.
- **Managed** developer environments are not affected, including the ones environment routing creates.
- Each user can create **only one** managed developer environment.

### 2.2 Managed developer environments

- The Developer Plan does **not** include Managed Environments rights. You need a **premium licence to run** apps and flows in a managed developer environment. Building and previewing do not need one.
  [Developer Plan](https://learn.microsoft.com/en-us/power-platform/developer/plan) (2026-10-26 [2026-10-29]),
  [Default environment routing](https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing) (2026-10-06 [2026-10-16])
- Routed developer environments do not use the tenant's Dataverse quota (same routing page).
- Only a **Power Platform admin** can turn on environment routing. It is off by default. Otherwise the docs say: ask your admin for a managed developer environment.
  [Create a developer environment](https://learn.microsoft.com/en-us/power-platform/developer/create-developer-environment) (2026-10-08 [2026-10-29])
- **What the Developer Plan still gives:**
  - It needs an organizational (Entra ID) account (no personal accounts).
  - It gives 750 flow runs a month and 2 GB of database.
  - It has no AI Builder or RPA rights.

### 2.3 Trial environments and trial licences

- A standard **trial environment** lasts **30 days**. You can extend it once, by 30 days, in the last 7 days. It then gets disabled and deleted. You need a licence with trial rights, and there is one trial per user.
  [Trial environments](https://learn.microsoft.com/en-us/power-platform/admin/trial-environments) (2026-10-08 [2026-10-16])
- **Power Apps trial:** 30 days. **Power Automate trial:** 90 days, with premium features but no AI Builder credits.
  [Power Automate licence types](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types) (2026-09-22)

### 2.4 Capacity and the default environment

- A production or sandbox environment needs at least **1 GB of free database capacity** in the tenant. Microsoft 365-only users cannot create or manage environments.
  [Create an environment](https://learn.microsoft.com/en-us/power-platform/admin/create-environment) (2026-10-08 [2026-10-16])
- You **can** build in the default environment (the Copilot Studio first-run experience puts you there). Microsoft advises a separate environment for premium and custom connectors, and a non-default environment for anything going to production.
  [Environments first-run experience](https://learn.microsoft.com/en-us/microsoft-copilot-studio/environments-first-run-experience) (2026-11-23)

### 2.5 Microsoft 365 Developer Program

Source: [Developer Program FAQ](https://learn.microsoft.com/en-us/office/developer-program/microsoft-365-developer-program-faq) (2026-09-04 [2026-11-23])

- **Who qualifies for the E5 sandbox:** Visual Studio Professional or Enterprise subscribers, some partner programme members, and Premier or Unified Support customers. Not everyone.
- **What you get:**
  - Microsoft 365 E5 with 25 licences, for up to 90 days.
  - It may need to be recreated every 90 days.
  - Setup needs a linked billing account.
- **What is missing:** only Office-included Power Apps and Power Automate (standard connectors). No Copilot Studio licence is listed. Sandboxes created from July 2026 can buy add-ons such as Microsoft 365 Copilot.

---

## 3. Licences and cost

### 3.1 Copilot Studio trial

Source: [Requirements, licensing and subscriptions](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions) (2026-10-27)

- You sign up yourself, with an **organizational (Entra ID) account**. Admins can block self sign-up.
- **The first trial length is NOT CONFIRMED.** The page does not state it.
- When it expires you can extend it by 30 days. Agents keep working for up to 90 days after expiry.
- **Trial limit:** "You can test your agents using the test chat panel. However, you can't publish the agent." So there are no channels on a trial.

### 3.2 How people get Copilot Studio

Source: [Billing and licensing](https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing) (2026-11-04 [2026-11-17])

- Messages were renamed **Copilot Credits** on 1 Sep 2025.
- **Ways to get author access:**
  - a Copilot Studio user licence (free, but the tenant needs a prepaid pack);
  - the "Copilot Studio authors" group (pay-as-you-go);
  - a Microsoft 365 Copilot licence;
  - a trial.
- **Pay-as-you-go:** an Azure subscription linked to environments through a billing policy, billed monthly for credits actually used.
- **Prepaid credits** do not carry over between months.
- Agents are **blocked at 125%** of prepaid capacity unless pay-as-you-go is linked.
  [Copilot Credits management](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) (2026-11-24 [2026-11-25])
- **List prices** ([Copilot Studio pricing](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio), page has no date):
  - 25,000 credits for 200 USD per pack per month.
  - Microsoft 365 Copilot is 30 USD per user per month.
  - The pay-as-you-go price per credit is **NOT CONFIRMED** on the page.

### 3.3 What things cost in credits

Source: [Copilot Credits management](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) (2026-11-24 [2026-11-25])

| Feature | Credits |
| --- | --- |
| Classic answer | 1 |
| Generative answer | 2 |
| Agent action | 5 |
| Tenant graph grounding | 10 |
| Agent flow actions | 13 per 100 actions |
| Basic AI tools | 1 per 10 responses |
| Standard AI tools | 15 per 10 responses |
| Premium or reasoning | 10 per 1,000 tokens |
| Content processing | 8 per page |
| Computer use | 5 per step (15 with premium models), see [Computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use) (2026-10-20) |

**Important exceptions:**

- These rates are **no charge** for a Microsoft 365 Copilot-licensed user who uses an employee-facing agent under their own identity. This does not cover autonomous runs, computer use or the Microsoft Copilot harness.
- Agent flow runs **from the test chat are free**. This is good news for learners.

### 3.4 Microsoft 365 Copilot and Copilot Chat

- A Microsoft 365 Copilot licence covers agent use in Microsoft Copilot, Teams and SharePoint ([Billing and licensing](https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing)). External channels need a standalone licence (pricing page).
- **Copilot Chat users without billing** can build and use agents grounded on instructions and the web. SharePoint, connector and Dataverse grounding needs pay-as-you-go or a Microsoft 365 Copilot licence.
  [Extensibility prerequisites](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/prerequisites) (2026-11-16)
- **Conflict in the docs:** the same page says Copilot Studio "is available to all Microsoft 365 users" and also that a Microsoft 365 Copilot licence is "required for authoring agents in Copilot Studio". **Treat as unresolved.**

### 3.5 Premium connectors

- Microsoft 365 licences and Power Automate Free cover **standard connectors only**. Premium connectors, custom connectors and on-premises gateways need a premium licence ([Power Automate licence types](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types)).
- Microsoft 365 Dataverse rights do **not** let users run standalone apps, premium flows or Copilot Studio agents.
  [Pricing and billing SKUs](https://learn.microsoft.com/en-us/power-platform/admin/pricing-billing-skus) (2026-10-06)
- Whether the HTTP connector is premium: **NOT CONFIRMED** (we did not open the connector list).

### 3.6 Managed Environments licensing

Source: [Managed Environments licensing](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing) (2026-08-31 [2026-09-01])

- **Licence rule:** once an environment is managed, **all active use** needs a standalone premium licence or a pay-as-you-go meter.
- **Licences that qualify:**
  - Power Apps Premium;
  - Power Automate Premium;
  - Copilot Studio;
  - "Copilot Studio for Microsoft 365 Copilot", only for Copilot Studio features;
  - Power Pages and Dynamics 365.
- Trials count, but only for 30 days.
- **Enforcement:** from **February 2027**, unlicensed users are blocked from opening apps in managed environments.

### 3.7 Account rules

- **Guest users cannot use Copilot Studio.** [Licensing requirements](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing) (2026-05-04 [2026-08-03])
- End users of a published agent do not need a special licence.

---

## 4. What needs an admin

This table drives the `needs-admin` label. "Env admin" means the Environment Admin security role in one environment. "PP admin" means the Entra role Power Platform Administrator (or Dynamics 365 Administrator or Global Administrator).

| Action | Who can do it | Source |
| --- | --- | --- |
| Create environments when creation is restricted | PP admin | [Control environment creation](https://learn.microsoft.com/en-us/power-platform/admin/control-environment-creation) (2026-10-06) |
| Turn Managed Environments on or off | PP admin only (not Env admin) | [Enable Managed Environments](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable) (2026-06-24) |
| Turn on environment routing (managed developer environments) | PP admin | [Default environment routing](https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing) |
| Data policies for your own environments | Env admin (cannot override tenant policies) | [Copilot Studio data policies](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention) (2026-10-01 [2026-11-17]) |
| Tenant-wide data policies; advanced connector policies | PP admin | [Advanced connector policies](https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies) (2026-11-18) |
| Sharing limits for agents | PP admin (Managed Environments feature) | [Sharing controls](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-sharing-controls-limits) (2026-11-04) |
| Share an agent with co-authors | Maker (they need Environment Maker); only a System Administrator can assign roles while sharing | [Share agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-share-bots) (2026-07-30) |
| Publish to Teams and Microsoft 365 Copilot for "teammates and shared users" | Maker, no admin | [Publish to Teams](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams) (2026-11-19) |
| Publish to "everyone in my org" (org catalog) | Teams or Microsoft 365 admin must approve | same page; [Manage Power Platform apps in Teams](https://learn.microsoft.com/en-us/microsoftteams/manage-power-platform-apps) (2026-05-22) |
| Allow generative AI data movement across regions, Bing search | PP admin | [Geographic availability](https://learn.microsoft.com/en-us/power-platform/admin/geographical-availability-copilot) (2026-11-10) |
| Turn on external models (Anthropic, others) | Admin, in both the PP admin center and the Microsoft 365 admin center | [External models](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-select-external-response-model) (2026-11-19) |
| Pay-as-you-go billing policy | Env admin for their own environments, plus Azure subscription Owner or Contributor | [Set up pay-as-you-go](https://learn.microsoft.com/en-us/power-platform/admin/pay-as-you-go-set-up) (2025-09-30 [2026-08-14]) |
| Allocate Copilot Credits and per-agent limits | Admin in PP admin center (exact roles **NOT CONFIRMED**) | [Manage Copilot Credits](https://learn.microsoft.com/en-us/power-platform/admin/manage-copilot-studio-copilot-credits-capacity) (2026-11-18) |
| Transcript settings per environment | Env admin; viewing transcripts in Power Apps needs Bot Transcript Viewer | [Transcript controls](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-transcript-controls) (2026-08-27) |
| Block Application Insights for agents | PP admin (data policy) | [Capture telemetry](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-bot-framework-composer-capture-telemetry) (2026-07-28) |
| External threat detection | PP admin, plus an Entra app registration with a federated credential | [External security provider](https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider) (2026-06-01) |
| See all agents in Inventory; block or delete agents | Global, PP, Dynamics 365 admin, Global reader; AI admin and AI reader see AI resources only | [Inventory](https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory) (2026-11-06) |
| Create a service principal (application user) for CI | Admin rights in the environment and in Entra (exact roles **NOT CONFIRMED**) | [pac admin](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/admin) (2026-10-25) |

**Two traps to teach:**

- The "Copilot Studio authors" setting **adds** people. It does not block anyone who has another licence or a trial. To control who can build, use environment security groups and the Environment Maker role.
  [Authors access](https://learn.microsoft.com/en-us/troubleshoot/power-platform/copilot-studio/licensing/authors-access) (2026-10-29)
- Data policy enforcement is on for all tenants and exemptions are no longer supported ([Copilot Studio data policies](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention)).

---

## 5. Source control and automation

### 5.1 What travels in a solution

Sources:

- [ALM guidance for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/alm) (2026-11-25)
- [Export and import agents with solutions](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export) (2026-04-30 [2026-11-27])

**Travels:**

- the agent and its instructions;
- topics, flows and environment variables, after you run **Add required objects**;
- custom connectors (import them first);
- connection references (the definition only, not the connection).

**Child agents and MCP servers** only travel if you run Add required objects and export again ([Agent solution mapping](https://learn.microsoft.com/en-us/troubleshoot/power-platform/copilot-studio/lifecycle-management/agents-solution-mapping), 2026-03-10). How MCP connections get remapped on import is **NOT CONFIRMED**.

**Does NOT travel. You must set it up again after import:**

- the connections behind connection references;
- manual authentication settings;
- Application Insights settings;
- Direct Line and web channel security;
- deployed channels (Teams, Microsoft 365 Copilot);
- sharing.

**Other gaps:**

- Comments on topics are not exported.
- The agent icon and channel details may come over empty.
- A topic with a "." in its name blocks export.
- You must **publish after import** before you can share.
- You need at least **System Customizer**.
- Some knowledge sources "might not be included if they're stored as separate resources". Whether SharePoint knowledge needs setting up again is **NOT CONFIRMED**.

### 5.2 The Power Platform CLI (`pac`)

**Install:** [CLI introduction](https://learn.microsoft.com/en-us/power-platform/developer/cli/introduction) (2026-08-04)

- Three ways: the VS Code extension, the .NET tool (Windows, Linux, macOS) or the Windows MSI.
- `pac data` and `pac package deploy` are **Windows only**, and not in the .NET tool install, even on Windows. So a bash setup script **cannot** load sample data with `pac data`.

**Sign in:** [pac auth](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/auth) (2026-10-25)

- Interactive by default.
- `--deviceCode` for Codespaces or WSL.
- Service principal with secret or certificate.
- `--githubFederated` and `--azureDevOpsFederated` (no secrets).
- `--managedIdentity`.

**Solutions:** [pac solution](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/solution) (2026-10-25)

- The main commands are `export`, `import`, `unpack`, `pack`, `clone`, `sync`, `create-settings`, `check` and `publish`.
- `import` takes `--settings-file` (connection references and environment variables) and `--publish-changes`.
- **Two source formats:**
  - `unpack` still defaults to the older XML format.
  - A newer **YAML "source control format"** is what Git integration and `pac solution clone` produce. It needs CLI 2.4.1 or later, and `pack` detects it automatically.
  - The YAML format is required for canvas apps and modern flows.
  - SolutionPackager.exe "is no longer the recommended way"; `pac solution` includes it. [Solution packager](https://learn.microsoft.com/en-us/power-platform/alm/solution-packager-tool) (2026-10-30)
- **Deployment settings file:** a JSON file with `EnvironmentVariables` (SchemaName, Value) and `ConnectionReferences` (LogicalName, ConnectionId, ConnectorId). **The connections must already exist** in the target environment.
  [Connection references and environment variables](https://learn.microsoft.com/en-us/power-platform/alm/conn-ref-env-variables-build-tools) (2021-08-20, old page, still linked)

**Agents:** [pac copilot](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/copilot) (2026-10-25)

- A full local round trip: `init`, `clone`, `pull`, `push` and `pack`. `pack` works offline and builds a solution zip.
- Also `list`, `create` (from a template), `extract-template`, `publish`, `status`, `delete` and `mcp --run`.

**Environments:**

- `pac env list | select | who | list-settings | update-settings`.
  [pac env](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/env) (2026-10-25)
- `pac admin create | reset | delete | set-governance-config` (turns Managed Environments on), plus `create-service-principal` and `assign-user`.
  [pac admin](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/admin) (2026-10-25)

**Sample data:** `pac data export/import` uses Configuration Migration schema files, is meant for configuration data, and runs on Windows only.
[pac data](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/data) (2026-10-25)

### 5.3 Native Git integration

- **Azure DevOps:** the setup page has no preview banner ([Connect to Azure DevOps](https://learn.microsoft.com/en-us/power-platform/alm/git-integration/connecting-to-azure-devops), 2026-08-19). An explicit "GA" statement is **NOT CONFIRMED**.
- **GitHub: preview.** It needs a GitHub App, a private key in Azure Key Vault, and an org owner to approve the OAuth app.
  [Connect to GitHub](https://learn.microsoft.com/en-us/power-platform/alm/git-integration/connecting-to-github) (2026-09-01)
- Both need **Managed Environments** and System Administrator. Use it for development environments only.
- You can start it from Solutions in Copilot Studio ([Connecting to Git](https://learn.microsoft.com/en-us/power-platform/alm/git-integration/connecting-to-git), 2026-08-19). Whether every agent component serializes cleanly is **NOT CONFIRMED**.

### 5.4 Copilot Studio extension for VS Code

Source: [VS Code extension overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/visual-studio-code-extension-overview) (2026-07-24)

- **GA.**
- **What it does:**
  - clones an agent to local YAML;
  - edits it with IntelliSense;
  - pushes changes straight to the cloud agent.
- It works on the full agent definition, not only the solution file.
- The ALM guide notes a separate **Copilot Studio CLI (preview)**. Service-principal deploys from CI are "not yet available" for that CLI.

### 5.5 Pipelines, GitHub Actions and Azure DevOps

- **Power Platform Pipelines** ([Pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines), 2026-11-06):
  - The host should be a production environment.
  - Target environments **must be Managed Environments**; development environments need not be.
  - Pipelines deploy managed solutions only, in the same tenant.
  - From Oct 2026, deploying to an unmanaged target starts a 30-day window, after which it is blocked.
- **GitHub Actions for Power Platform** ([available actions](https://learn.microsoft.com/en-us/power-platform/alm/devops-github-available-actions), 2026-10-28):
  - Use `@v1`. The main actions are `actions-install`, `who-am-i`, `export-solution`, `import-solution`, `unpack-solution`, `pack-solution`, `clone-solution`, `check-solution` and `publish-solution`.
  - Runs on Windows and Linux runners.
  - Latest release seen: v1.9.2, "Updated pac cli to 2.7" ([releases](https://github.com/microsoft/powerplatform-actions/releases)); the year is not shown.
- **Azure DevOps Build Tools 2.0** is pac-based. Use workload identity federation for the service connection.
  [Build Tools](https://learn.microsoft.com/en-us/power-platform/alm/devops-build-tools) (2026-08-19)

### 5.6 Managed vs unmanaged, in three lines

- **Unmanaged** solutions are what you build in and keep in Git.
- **Managed** solutions are the build output for test and production; you cannot edit or export them.
- Always use **your own publisher** and prefix, because the prefix cannot be changed later.
  [Solution concepts](https://learn.microsoft.com/en-us/power-platform/alm/solution-concepts-alm) (2025-01-29)

### 5.7 What a script can do, and what needs a person

| Step | Script (`pac`) | Needs the UI or an admin |
| --- | --- | --- |
| Sign in | Yes (interactive, device code, service principal, federated) | |
| Create or reset an environment, turn on Managed Environments | Yes, **with admin rights** | PP admin |
| Pack, import, publish a solution | Yes | |
| Set environment variables and connection references at import | Yes, with a settings file | The **connections** themselves (OAuth sign-in) must exist first. No documented `pac` command creates an OAuth connection (**NOT CONFIRMED** either way) |
| Load sample Dataverse rows | Windows: `pac data import`. Other systems: the Dataverse Web API with a token | |
| Publish the agent | Yes (`pac copilot publish`) | |
| Authentication settings, App Insights, web channel security | | UI after every import |
| Share the agent | | UI |
| Teams and Microsoft 365 Copilot channel | | UI; org-wide needs admin approval |
| Entra app registration and admin consent for manual auth | | Entra admin (**NOT CONFIRMED** in this round) |
| Git integration setup | | UI, Key Vault, GitHub org owner |

---

## 6. Copilot Studio features today (names to use in modules)

### 6.1 The big change: harnesses

- Copilot Studio now has three runtimes, called **harnesses**:
  - **Microsoft Copilot harness:** reasoning-heavy, multi-step work, with skills, memory, a sandbox and native Office files.
  - **Customer Conversation harness:** voice and chat contact-centre work.
  - **Standard harness:** rule-based agents and agent flows.
  [Harnesses overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview) (2026-11-13 [2026-11-27])
- A page of 16 December 2026 names a fourth, the **Copilot chat harness**, for agents inside Microsoft Copilot. The home page now starts with the Microsoft Copilot harness. The standard harness is behind **Open classic experience** ([Switch experiences](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/switch-experiences)).
- Most feature pages below describe the **standard harness**.
- The **Microsoft Copilot harness GA status is NOT CONFIRMED**. "Upgrade agents to the Microsoft Copilot harness" is labelled preview.
- AB-620 and APL-6006 are moving to the Microsoft Copilot harness (section 8).

### 6.2 Orchestration

- New agents use **generative orchestration** by default: it picks topics, tools, agents and knowledge by their descriptions. Classic orchestration matches trigger phrases.
  [Generative orchestration](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions) (2026-11-09 [2026-11-10])
- Instructions can reference agents, tools and variables with "/". Power Fx works in tool inputs and child agent conditions.

### 6.3 Knowledge

Source: [Knowledge in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio) (2026-07-21 [2026-11-27])

- **Sources:**
  - public websites;
  - file upload;
  - SharePoint;
  - Dataverse;
  - Azure AI Search;
  - real-time connectors (preview);
  - unstructured data.
- **Limits with generative orchestration:** 25 websites and 25 SharePoint URLs. Uploaded files do not count toward the 25.
- **File upload:** up to 512 MB per file and 500 files per agent. It needs Dataverse search.
  [File upload](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-file-upload) (2026-09-29)
- **Tenant graph grounding** needs "Authenticate with Microsoft" and a Microsoft 365 Copilot licence in the tenant, and it costs extra.
- **Settings:** "Allow ungrounded responses", and "Use information from the web" (Bing).

### 6.4 Tools

Source: [Add tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent) (2026-11-16 [2026-12-02])

- **Tool types:**
  - prebuilt connector;
  - custom connector;
  - agent flow;
  - prompt;
  - REST API;
  - **MCP**;
  - computer use.
- Up to 128 tools per agent; 25 to 30 is recommended. Credentials are **End user** (default) or **Maker-provided**.
- **MCP:** no preview label, and it needs generative orchestration.
  - It supports tools and resources, not prompts.
  - **Streamable HTTP only.** SSE is no longer supported after August 2025.
  - **Auth:** none, API key, or OAuth 2.0 (dynamic discovery, dynamic, or manual).
  - **Two ways to add a server:** the MCP wizard, or a custom connector with `x-ms-agentic-protocol: mcp-streamable-1.0`.
  [Add an MCP server](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent) (2026-11-18 [2026-11-20])
- **Agent flows:** deterministic, billed on Copilot Studio capacity. They need the "When an agent calls the flow" trigger.
  [Agent flows](https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-overview) (2026-11-03 [2026-11-12])

### 6.5 Multi-agent

Source: [Add other agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents) (2026-11-12 [2026-11-18])

- **Child agents:** no preview label.
- **Connected Copilot Studio agents:** no preview label. They need the same environment, the agent published, and "Let other agents connect" turned on.
- **A2A protocol:** no preview label. Auth is none, API key or OAuth 2.0.
  [A2A](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-agent-to-agent) (2026-08-26 [2026-11-18])
- **Microsoft Foundry agents: preview.** The agent must come from the new Foundry portal, with the Activity protocol endpoint on.
  [Foundry agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-foundry-agent) (2026-08-26)
- **Fabric data agents** and **Microsoft 365 Agents SDK agents:** preview.

### 6.6 Autonomous agents and human review

- **Event triggers:** no preview label. They need generative orchestration, run only with maker credentials, and each payload is billed.
  [Triggers](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about) (2026-11-03)
- **Deep reasoning: preview,** US and EU only.
  [Reasoning models](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-reasoning-models) (2026-11-24)
- **Multistage and AI approvals: preview** ("Run a multistage approval" in the Human review connector).
  [Advanced approvals](https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-advanced-approvals) (2025-09-04 [2026-10-15])

### 6.7 Models

Source: [Select the agent's model](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-select-agent-model) (2026-11-24 [2026-11-25])

- The default is **"GPT Chat Latest"**.
- The page lists Anthropic Claude models as GA. They need an admin to turn them on, and data may cross regions outside the US.
- **The page contradicts itself:** it lists several GPT versions as GA and also as retiring in Oct and Nov 2026. In the repo, say "GPT Chat Latest" and avoid version numbers.
- **Bring your own model from Microsoft Foundry: prompts only** (chat-completions endpoints).
  [Bring your own model](https://learn.microsoft.com/en-us/microsoft-copilot-studio/bring-your-own-model-prompts) (2026-07-14)
- Using your own model as the agent's main model: **NOT CONFIRMED**.

### 6.8 Quality and monitoring

- **Agent evaluation:** no preview label.
  - Test sets can be generated, imported or written by hand, single-turn or multi-turn.
  - It has safety evaluators and a REST API.
  - It does **not** support agents with "Authenticate manually".
  [Agent evaluation](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro) (2026-10-05)
- **Application Insights:** agent-level telemetry has no preview label. The dashboard workbook and environment-level telemetry are preview ([Capture telemetry](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-bot-framework-composer-capture-telemetry)).
- **Transcripts:**
  - They are kept in Dataverse, and a bulk-delete job removes records older than 30 days by default.
  - They are **not stored in developer environments**.
  [Transcripts in Power Apps](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-transcripts-powerapps) (2026-08-27)

### 6.9 Authentication and channels

- **Options:** No authentication, Authenticate with Microsoft, or Authenticate manually (Entra ID or generic OAuth 2).
  - "Authenticate with Microsoft" is required for the Teams and Microsoft 365 channel.
  [End-user authentication](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-end-user-authentication) (2026-10-21)
- **Channels:**
  - Teams and Microsoft 365 Copilot;
  - SharePoint;
  - WhatsApp;
  - demo and custom website;
  - mobile app;
  - Facebook;
  - Azure Bot Service channels.
  [Channels](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-fundamentals-publish-channels) (2026-09-16 [2026-10-16])

### 6.10 Responsible AI

- **Content moderation:**
  - Low to High (High is the default).
  - You can set it per agent, per generative answers node or per prompt.
  - Built-in protection against prompt injection (user prompts and cross-prompt) is on by default ([Knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio)).
- **External threat detection:** preview, and needs an admin ([External security provider](https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider)).
- **Audit:**
  - Audit records include `JailbreakDetected` and `XPIADetected`.
  [Audit for Copilot](https://learn.microsoft.com/en-us/purview/audit-copilot) (2026-08-26)
- **Purview for Copilot Studio:**
  - DSPM for AI, audit, sensitivity labels, DLP and eDiscovery.
  - Agents on non-Microsoft channels need Purview pay-as-you-go.
  [Purview and Copilot Studio](https://learn.microsoft.com/en-us/purview/ai-copilot-studio) (2026-05-01)

### 6.11 Governance and lifecycle

- **CoE Starter Kit:**
  - It is "no longer actively maintained".
  - Use Inventory, Usage, Monitor and Actions in the admin center instead.
  [CoE Starter Kit](https://learn.microsoft.com/en-us/power-platform/guidance/coe/starter-kit) (2026-05-07)
- **Microsoft Agent 365:**
  - It is GA for commercial customers, per user.
  - It offers an agent registry and map in the Microsoft 365 admin center.
  [Agent 365 overview](https://learn.microsoft.com/en-us/microsoft-agent-365/overview) (2026-11-11)
- **Entra Agent ID:**
  - Since May 2026, every new Copilot Studio agent gets one, and you cannot opt out.
  [Entra agent identities](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities) (2026-08-21)
- **Advanced connector policies:**
  - They are an allow-list for certified connectors and MCP servers.
  - Copilot Studio channel and knowledge controls are moving into new agent settings (preview).
  [Advanced connector policies](https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies) (2026-11-18)

### 6.12 Microsoft 365 Copilot extensibility

Source: [Extend Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/) (2026-11-11 [2026-11-30])

- The docs are now organized around **plugins**.
- **Declarative agents** have:
  - an identity;
  - instructions;
  - knowledge;
  - capabilities: actions, skills, connectors and MCP.
  [Declarative agents](https://learn.microsoft.com/en-us/plugins/overview-declarative-agent) (2026-11-16)
- **Tools** ([Choose tools](https://learn.microsoft.com/en-us/plugins/choose-plugin-development-tools), 2026-11-16):
  - **Work IQ Dev Tools** is now the default pro-dev path.
  - **Microsoft 365 Agents Toolkit** gives you lower-level JSON or TypeSpec control.
  - **Agent Builder** is a guided builder.
  - **Copilot Studio** is the low-code path.
- **NOT CONFIRMED:** the status of API plugins, and whether Agent Builder is GA.

---

## 7. Azure parts (fusion modules)

- **Azure free account:** 200 USD credit for up to 30 days, then move to pay-as-you-go or services stop ([Azure account](https://azure.microsoft.com/en-us/pricing/purchase-options/azure-account), no date).
- **Azure AI Search** (renamed Foundry IQ in November 2026, see [old names and new names](names-old-and-new.md))**:**
  - **Free tier:** 50 MB, 3 indexes, one per subscription, and it may be deleted when inactive.
  - **Serverless tier:** a newer tier, billed since 13 Sep 2026.
  [Search limits](https://learn.microsoft.com/en-us/azure/search/search-limits-quotas-capacity) (2026-11-24 [2026-11-30])
- **Models:**
  - A "Free tier (Tier 0)" quota exists, but free-trial subscriptions cannot get increases.
  - Whether a free account lands in Tier 0 is **NOT CONFIRMED**.
  - Expect to need a pay-as-you-go subscription for model deployments.
  [Foundry quotas](https://learn.microsoft.com/en-us/azure/foundry/openai/quotas-limits) (2026-08-20)

---

## 8. Certifications

| Code | Title | Status (3 Dec 2026) | Link |
| --- | --- | --- | --- |
| AB-620 | AI Agent Builder Associate | Live. Being updated to the Microsoft Copilot harness by 18 Dec 2026; "Configure topics" and "Integrate agents with Azure" are removed from the skills | [Cert](https://learn.microsoft.com/en-us/credentials/certifications/ai-agent-builder-associate/), [study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ab-620) (2026-10-10 [2026-11-30]) |
| AB-410 | Intelligent Applications Builder Associate | Live, update due 18 Dec 2026 | [Cert](https://learn.microsoft.com/en-us/credentials/certifications/intelligent-applications-builder-associate/) (2026-11-19) |
| AB-100 | Agentic AI Business Solutions Architect Expert | Live; also needs one of AB-620, AB-410, PL-400, AI-103 and others | [Cert](https://learn.microsoft.com/en-us/credentials/certifications/agentic-ai-business-solutions-architect/) (2026-11-21) |
| APL-6006 | Applied Skill: Build an agent in Microsoft Copilot Studio | Live; rebuilt for the Microsoft Copilot harness on 13 Nov 2026 | [Applied Skill](https://learn.microsoft.com/en-us/credentials/applied-skills/build-an-agent-in-microsoft-copilot-studio/) (2026-11-17) |
| PL-200 | Power Platform Functional Consultant | **Retired** 31 Aug 2026 | [Page](https://learn.microsoft.com/en-us/credentials/certifications/power-platform-functional-consultant-associate/) |
| PL-600 | Power Platform Solution Architect | **Retired** 30 Jun 2026 | [Page](https://learn.microsoft.com/en-us/credentials/certifications/power-platform-solution-architect-expert/) |

**NOT CONFIRMED:**

- AB-100 domain weights.
- The full list of Copilot Studio Applied Skills. "Create agents in Microsoft Copilot Studio" and APL-6000 "Enhance agents with autonomous capabilities" were seen in search results only.

---

## 9. Open questions (to check in a real environment)

1. How long the first Copilot Studio trial lasts.
2. Whether `pac solution clone` and `pac copilot pack` give clean, readable diffs for agents, topics and MCP tools.
3. Whether SharePoint knowledge and MCP connections need setting up again after a solution import.
4. Whether a script can create an OAuth connection, or whether this is always a UI step.
5. Which admin roles can allocate Copilot Credits to an environment.
6. Whether the HTTP connector is premium.
7. The Microsoft 365 Copilot licence conflict in section 3.4.
8. Whether the Microsoft Copilot harness is GA, and how much of this course should target it.
