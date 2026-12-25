# 00. Setup, licences and cost safety

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `trial` `needs-licence` | 2 h | AB-620 (ALM basics) | 0 |

**What you will be able to do:**

- explain which licence and environment you need for Copilot Studio work, and who has to give them to you;
- import the Fernhollow Help reference solution into your environment with one script;
- deploy and remove the Azure parts with `azd`;
- keep cost under control from day one.

**Before you start:** read [COSTS-AND-LICENCES.md](../../COSTS-AND-LICENCES.md). It takes 5 minutes.

## Choose your setup

Pick the path that matches what you have. You can change paths later; nothing in the repo is tied to one licence or one Azure subscription. The full table, with modules per path, is in the [README](../../README.md#choose-your-setup).

| Path | Do these tasks | Skip |
| --- | --- | --- |
| **Local only** (no tenant yet) | 1 (read it), 3, plus "Local work" below | 2, 4 to 7 until you have an environment |
| **Copilot Studio trial or trial environment** | 1 to 5 | 6 and 7 if you have no Azure |
| **Managed developer environment or an existing team or enterprise environment** | 1, 3 to 7 | 2 |
| **Existing Azure resources** | Task 6, after setting `AZURE_EXISTING_SEARCH_ENDPOINT` and/or `AZURE_EXISTING_FOUNDRY_ENDPOINT`. For your own search service, read the note in task 6 first | |

**Local work (no tenant, no Azure):**

```powershell
python -m venv .venv                                         # a private place for the test tools
.venv/Scripts/Activate.ps1                                   # macOS and Linux: source .venv/bin/activate
python -m pip install --require-hashes -r scripts/requirements-ci.txt
python scripts/check_repo.py                                 # repo checks
python -m pytest -q src/azure/asset_api/tests                # asset API tests
python scripts/index_knowledge.py --dry-run                  # see how knowledge is split for search
pac solution pack --zipfile out/FernhollowAgents.zip --folder src/solutions/FernhollowAgents --packagetype Unmanaged   # works offline
```

To run the API itself, install [Azure Functions Core Tools](https://learn.microsoft.com/en-us/azure/azure-functions/functions-run-local), then run `func start` in `src/azure/asset_api`. You can open `http://localhost:7071/api/health` and `http://localhost:7071/api/assets/FHW-104233`. Local runs skip the function key.

## 1. The idea in plain words

**Environments:**

- Copilot Studio agents live in a **Power Platform environment**: a container for agents, flows, data (Dataverse) and settings.
- A tenant can have many environments: one for each developer, shared sandboxes, test and production.

**Solutions:**

- You never copy an agent by hand from one environment to another. You put it in a **solution**, a package you can export, keep in Git and import somewhere else.
- This repo keeps the solutions as readable source files in `src/solutions`. A script packs them and imports them into your environment.

**Azure:**

- Some parts of the reference solution run in **Azure**: a small API and a search index.
- `azd up` creates them and `azd down` removes them, so you only pay while you use them.

## 2. Architect depth

### Environments in December 2026

| Option | Who creates it | Licence to run apps and flows | Notes |
| --- | --- | --- | --- |
| **Managed developer environment** | You, if environment routing is on or your admin allows it; otherwise an admin | Premium licence | One per user. Best for this course. |
| **Sandbox** | Admin, or you if allowed and the tenant has 1 GB capacity | Premium licence if managed | Good for a shared team space |
| **Trial environment** | You, with a trial licence | Trial | Deleted after 30 days (one 30-day extension) |
| **Default environment** | Exists already | Standard connectors only without premium | Fine for a first look; not for solutions you share |
| ~~Unmanaged developer environment~~ | Retired | | No new ones since 15 Nov 2026; existing ones suspended 15 Dec 2026, deleted from 15 Jan 2027 |

**Things an architect must know:**

- **Managed Environments licensing.**
  - Turning on Managed Environments means every active user needs a premium licence, or a pay-as-you-go meter.
  - From February 2027, unlicensed users are blocked from opening apps.
  - Plan licences **before** you turn it on.
- **Guests.** Guest users cannot use Copilot Studio. Learners need member accounts.
- **Trial limits.** The Copilot Studio trial lets you build and test, not publish.
- **Who does what.**
  - Environment creation, Managed Environments and environment routing are Power Platform admin tasks.
  - Importing solutions needs System Customizer in the environment.

### What the setup script automates, and what it cannot

| Step | Automated? |
| --- | --- |
| Sign in (`pac auth create`) | Yes (browser or device code) |
| Pack solutions from source | Yes |
| Import Core with environment variable values, then Agents | Yes |
| Publish the agent | Tries `pac copilot publish`; falls back to the UI. Skip it with `-SkipPublish` |
| Upload knowledge files | **No.** Done in the UI (module 02 explains) |
| Create connections that need sign-in (OAuth) | **No.** Done in the UI |
| Authentication settings, sharing, Teams channel | **No.** Done in the UI after every import |
| Org-wide publishing | **No.** A Teams or Microsoft 365 admin approves |

Sources for this table are in [research notes, section 5](../../docs/research-notes.md#5-source-control-and-automation).

### Cost safety from day one

- **Power Platform:**
  - Test chat runs of agent flows are free.
  - Every published conversation uses Copilot Credits.
  - The setup script publishes the agent once. It costs nothing until someone chats with it on a channel, so do not add channels before you need them.
- **Azure:**
  - Use the `free` profile unless a module says `payg`.
  - The `payg` profile adds a budget alert. Set `AZURE_BUDGET_EMAIL` so you get it.
- **Teardown:**
  - Run `azd down --force --purge` at the end of every session.
  - Run `scripts/teardown` when you finish the course.

## 3. How it fits

```mermaid
flowchart LR
  repo[(Your fork<br/>src/solutions)] -- setup script<br/>pac pack + import --> env[Your managed developer<br/>environment or sandbox]
  repo -- azd up --> az[Azure resource group<br/>Function + AI Search]
  env --> cs[Copilot Studio<br/>Fernhollow Help]
  you([You]) -- manual steps<br/>knowledge, publish --> cs
```

## 4. Tasks

### Task 1: Find out what you have

**Cost:** `free-tier` · **Time:** 15 min

1. Sign in to [Copilot Studio](https://copilotstudio.microsoft.com) with your **work** account.
2. Open the environment picker (top right). Write down the environments you can see and their type.
3. Open the [Power Platform admin center](https://admin.powerplatform.microsoft.com) and check whether you can see your environments.
4. In Microsoft 365, check **My account, Subscriptions** for your licences.
5. Fill in this table for yourself:

| Question | Your answer |
| --- | --- |
| Organizational account (member, not guest)? | |
| Copilot Studio access: trial, licence, or Microsoft 365 Copilot? | |
| Environment to use, and its type | |
| Is it managed? | |
| Your security role in it (Environment Maker, System Customizer, System Administrator) | |
| Azure subscription you may use? | |

**Verify:**

- You can name one environment that is not the default and not production.
- You have at least System Customizer in it. That is enough for modules 00 to 04. Module 05 needs **System Administrator**, or an admin who does three of its tasks.
- If not, go to Task 2.

### Task 2: Get an environment (if you do not have one)

**Cost:** `trial` `needs-admin` · **Time:** 15 min, plus waiting for your admin

- **In a team or enterprise tenant:** ask the Power Platform admin for a **managed developer environment** or a seat in a shared **sandbox**. Send them [this list](../../COSTS-AND-LICENCES.md#5-who-has-to-do-what).
- **On your own with a trial:**
  1. In the Power Platform admin center, create a **trial** environment with a Dataverse database.
     Choose **EUR** as the currency.
  2. Note that it is deleted after 30 days.

**Currency:** ask your admin for **EUR** too. It cannot be changed later. If you already have an environment in another currency, keep it: only the label on amounts is different.

**Verify:** the environment appears in the Copilot Studio environment picker.

### Task 3: Install the tools

**Cost:** `free-tier` · **Time:** 20 min

**What each tool is for.** Install only what your path needs. The versions are the ones we checked on 24 Dec 2026: current, supported and with no open security advisory that we found. A newer patch release of the same line is fine.

| Tool | Why you need it | Version | Needed for |
| --- | --- | --- | --- |
| [Git](https://git-scm.com/downloads) | Copy the repo and send pull requests | 2.56.1 or later | Everything |
| [PowerShell 7](https://learn.microsoft.com/en-us/powershell/scripting/install/installing-powershell) (`pwsh`) | Runs `setup.ps1`. The older Windows PowerShell 5.1 blocks script files by default | 7.6.11 or 7.7.1 | Task 4 on Windows |
| [.NET SDK](https://dotnet.microsoft.com/download/dotnet/10.0) | Only to install `pac`. You write no .NET code | 10.0.405. Do not install .NET 8 or 9: their support ended on 10 Nov 2026 | Task 4 |
| Power Platform CLI (`pac`) | Packs the solutions and imports them into your environment | 2.17.1 | Task 4 |
| [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd) (`azd`) | Creates and removes the Azure parts with one command | 1.41.0. It must be 1.24.0 or later | Tasks 6 and 7 |
| [Python](https://www.python.org/downloads/) | Fills the search index, runs the local checks | 3.14.11. It must be 3.11 or later, and 3.13 or later to run the asset API on your computer | Tasks 6 and 7, local work |
| [Azure Functions Core Tools](https://learn.microsoft.com/en-us/azure/azure-functions/functions-run-local) (`func`) | Runs the asset API on your computer | 4.17.0 | Optional |
| [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli) (`az`) | Reads the function key in module 04. The Azure portal can do the same | 2.94.1 | Optional |

**On Windows:**

1. Install the tools you need:

   ```powershell
   winget install --id Git.Git --exact --source winget --version 2.56.1.2
   winget install --id Microsoft.PowerShell --exact --source winget --version 7.7.1.0
   winget install --id Microsoft.DotNet.SDK.10 --exact --source winget --version 10.0.405
   winget install --id Microsoft.Azd --exact --source winget --version 1.41.100
   winget install --id Python.Python.3.14 --exact --source winget --version 3.14.11
   ```

2. Open a **new** terminal with PowerShell 7 (`pwsh`), so it finds the new tools.
3. Install `pac`:

   ```powershell
   dotnet tool install --global Microsoft.PowerApps.CLI.Tool --version 2.17.1
   ```

4. Fork this repo on GitHub, then clone **your fork**.

**On macOS or Linux:** use the install pages in the table, then do steps 3 and 4.

**Stay safe:**

- Install only from the links and commands on this page. Do not copy install commands from a chat, a video or an issue.
- Run `setup.ps1` or `setup.sh` only from your own fork, and read it first. It runs with your rights in the environment.
- Use only the Fernhollow sample data. Never load real company data into the course environment.
- To keep your email address private in commits, use the [no-reply address](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/setting-your-commit-email-address) that GitHub gives you.

**Verify:**

- `git --version`, `pac help` and `azd version` each print a version.
- `dotnet --version` prints a number that starts with 10.

### Task 4: Import the reference solution

**Cost:** `trial` · **Time:** 15 min

From the repo root:

```powershell
./scripts/setup.ps1 -EnvironmentUrl https://<yourorg>.crm.dynamics.com
```

On macOS or Linux:

```bash
./scripts/setup.sh --environment-url https://<yourorg>.crm.dynamics.com
```

**What the script does with your account:**

- It runs `pac auth create`. A Microsoft sign-in page opens in your browser. You type your password on that page only, never in the terminal.
- `pac` then saves the sign-in on your computer, under the name `fernhollow-kit`, so the next commands know who you are and which environment to use. It is not saved in the repo.
- It shows you the environment and asks before it imports anything.
- It also **publishes** the agent. Publishing does not share it with anyone. To leave it unpublished, add `-SkipPublish` (PowerShell) or `--skip-publish` (bash).
- On a shared computer, run `pac auth clear` when you finish. It removes **all** saved `pac` sign-ins.

**Where to find the URL:** in Copilot Studio, Settings (gear), Session details, Instance URL. Or in the admin center.

**If you cannot open a browser** (Codespaces, WSL), add `-DeviceCode` (PowerShell) or `--device-code` (bash).

**Verify:**

- The script ends with "Done with the automated part".
- In Copilot Studio, **Fernhollow Help** is in your agents list.
- **Solutions** shows FernhollowCore and FernhollowAgents.

### Task 5: Finish the manual steps and say hello

**Cost:** `trial` · **Time:** 15 min

1. Open **Fernhollow Help**. Read its instructions (Overview). Note what it must never do.
2. Upload the seven knowledge files from `src/knowledge/` (all `.md` files except `README.md`) (Knowledge, Add knowledge, Upload file).
3. In the test pane, ask: "How many leave days can I carry over?"

**Verify:**

- The answer says **5 days**, used by **31 March**.
- It cites `hr-leave-policy.md`.

### Task 6: Deploy the Azure parts (free profile)

**Cost:** `free-tier` · **Time:** 20 min

1. Sign in and create an azd environment:

   ```powershell
   azd auth login
   azd env new fhw-dev
   azd env set DEPLOYMENT_PROFILE free
   ```

2. Deploy:

   ```powershell
   azd up
   ```

3. Show the outputs:

   ```powershell
   azd env get-values
   ```

4. Give the URL to Power Platform. Task 4 ran before the API existed, so `fhw_AssetApiBaseUrl` still has a placeholder. In [Power Apps](https://make.powerapps.com), open **Solutions**, **FernhollowCore**, **Environment variables**, **Asset API base URL**. Set **Current value** to `ASSET_API_BASE_URL` from step 3.

**Notes:**

- Do not run the setup script again only for this. It imports the repo version of the agent, which can overwrite your own changes.
- **Your own search service** (`AZURE_EXISTING_SEARCH_ENDPOINT`): the kit gives you no rights on it. Before `azd up`, allow role-based access on the service (Keys, **Both**), and give yourself **Search Service Contributor** and **Search Index Data Contributor**. Without them, the last step waits 10 minutes and fails.

- Pick a region that has Azure AI Search and Flex Consumption, for example `swedencentral`.
- The last step fills the search index. Your new permissions can take a few minutes to work, so it may print "Trying again" for up to 10 minutes. That is normal.
- `azd` installs the Python packages for that step in `scripts/.venv`, not in your main Python.
- If you already have a free search service in this subscription, run `azd env set AZURE_SEARCH_SKU basic`. This costs money, so tear it down the same day.

**Verify:**

- Opening `<ASSET_API_BASE_URL>/health` in a browser returns `{"status": "ok", ...}`.
- The postprovision step printed "Indexed 37 of 37 sections".

### Task 7: Practise teardown

**Cost:** `free-tier` · **Time:** 10 min

1. Remove the Azure parts:

   ```powershell
   azd down --force --purge
   ```

2. Check in the Azure portal that the resource group `rg-fhw-dev` is gone.
3. Leave the Power Platform solution in place. You need it for the next modules.

**Verify:** `azd env get-values` still works, but the resources are deleted. You can `azd up` again at any time.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Using a guest account | Copilot Studio refuses access | Ask for a member account in the tenant |
| Importing into the default environment | Works, but later modules need premium features, and you mix course work with personal work | Use a managed developer environment or sandbox |
| Running `setup.ps1` in Windows PowerShell 5.1 | "Running scripts is disabled on this system" | Open PowerShell 7 (`pwsh`) and run it there |
| `pac` is not found right after the install | The old terminal does not know the new tool | Open a new terminal |
| Importing Agents before Core | Import fails with missing dependencies once Agents uses Core's environment variables | The script imports Core first; do the same by hand |
| Committing `deployment-settings.json` | Your environment values end up in Git | It is git-ignored; only change the template |
| Forgetting `azd down` | Free tiers may become paid tiers or the free search service blocks the next deploy | Tear down after every session |
| Expecting the trial to publish | The trial only allows the test pane | Ask for a licence for module 10 |

## 6. Interview questions

1. *A customer wants 200 makers to build agents next month. What do you set up first?* Environment strategy (routing to managed developer environments, shared sandboxes, test and prod), licences planned before Managed Environments are turned on, data policies, a solution and ALM standard, and credit capacity with per-agent limits.
2. *Why keep agents in solutions?* Solutions give you versioned, movable packages; environment variables and connection references make them portable; managed solutions in test and prod stop direct edits.
3. *What cannot be automated when deploying a Copilot Studio agent, and how do you handle it?* Connections with sign-in, authentication settings, channels, sharing and org-wide approval. Script the rest, keep a post-deployment checklist, and use service principals and deployment settings files in pipelines.

More in [interview prep](../../docs/interview-prep.md).

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-620 | Test and manage agents: ALM and Pipelines (basics) |
| AB-100 | Deploy AI-powered business solutions: environment strategy |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Important changes coming](https://learn.microsoft.com/en-us/power-platform/important-changes-coming) (2026-11-23)
- [Managed Environments licensing](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing) (2026-08-31)
- [Copilot Studio licensing and trial](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions) (2026-10-27)
- [Power Platform CLI](https://learn.microsoft.com/en-us/power-platform/developer/cli/introduction) (2026-08-04)
- [Export and import agents with solutions](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export) (2026-04-30)
- [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) (read 2026-12-24)
- [azd hooks](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/azd-extensibility) (2026-06-12)
