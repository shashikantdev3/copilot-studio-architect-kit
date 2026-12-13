# Verification

This page says what has been **proven**, how, and when. It also lists what still needs a real test.

> **Rule:** a row says "Proven" only with a date, a commit and evidence (a CI run, a workflow run or screenshots). Writing the code is not proof. Packing is not proof that it imports.

## A. Current status

**Last updated:** 2026-12-13. **Real environment proof:** not yet run. **CI:** all jobs are green on `main` at `a656b56` ([CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47154418942), 2026-12-03). CI evidence below links the first fully green run that covers the item.

| # | Item | How it is checked | Status | Date | Commit | Evidence |
|---|---|---|---|---|---|---|
| 1 | Asset API unit tests pass | `pytest`, local and CI | **Proven in CI** | 2026-12-03 | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562) |
| 2 | Repo checks (labels, secrets, env URLs, style) | `scripts/check_repo.py`, local and CI | **Proven in CI** | 2026-12-03 | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562) |
| 3 | Knowledge split into search documents | `index_knowledge.py --dry-run` | **Proven in CI** (dry run; 27 sections when run locally) | 2026-12-03 | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562) |
| 4 | Solution XML, JSON and CSV files parse | Python parsers, local and CI | **Proven in CI**, YAML included | 2026-12-03 | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562) |
| 5 | Setup and teardown scripts parse | PowerShell parser, `bash -n` | Passed locally (not part of CI) | 2026-12-13 | `a656b56` | local run |
| 6 | Both solutions pack | `pac solution pack` (pac 2.16.1, Windows, portable copy); also in CI | **Proven in CI:** both solutions pack. Checked by hand on the local zips: the bot, 4 bot components and 2 environment variable definitions are inside. Packing is not proof of import (items 10 and 11) | 2026-12-03 | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562) |
| 7 | Bicep builds and lints | `bicep build` and `bicep lint` (Bicep 0.49.2, portable copy); also `az bicep build` in CI | **Proven in CI:** `az bicep build`. `bicep lint` passed locally only, with no warnings. This proves syntax and types, not that Azure accepts the deployment | 2026-12-03 | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562) |
| 8 | Markdown lint and links | markdownlint, lychee in CI | **Proven in CI** | 2026-12-03 | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562) |
| 9 | Docs site builds | MkDocs in CI | **Proven in CI**, and the [site](https://shashikantdev3.github.io/copilot-studio-architect-kit/) is live | 2026-12-03 | `95976b7` | [Docs run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47033401159) |
| 10 | FernhollowCore imports | Real import | **Not yet proven** | | | |
| 11 | FernhollowAgents imports; agent appears in Copilot Studio | Real import | **Not yet proven** | | | |
| 12 | Agent answers the 3 smoke questions with citations | Test pane, after uploading knowledge | **Not yet proven** | | | |
| 13 | `pac copilot publish` works from the script | Real run | **Not yet proven** | | | |
| 14 | Teardown removes the agent and solutions | Real run | **Not yet proven** | | | |
| 15 | `azd up` (free profile) deploys | Real run | **Not yet proven** | | | |
| 16 | Postprovision hook creates and fills the search index | Real run | **Not yet proven** | | | |
| 17 | Asset API `/health` and `/assets/FHW-104233` respond | Real run | **Not yet proven** | | | |
| 18 | `azd down --force --purge` removes everything | Real run | **Not yet proven** | | | |
| 19 | `azd up` (payg profile): model deployment and budget | Real run | **Not yet proven** | | | |
| 20 | Evaluation set run and recorded | Copilot Studio evaluation or test pane | **Not yet proven** | | | |
| 21 | Solution Checker results | `pac solution check` in the proof workflow | **Not yet run** | | | |
| 22 | Proof workflow signs in with OIDC (`pac --githubFederated`, `azd` federated) | Manual workflow run | **Not yet proven** | | | |
| 23 | `render_connector.py` writes the connector with the real host | Local run with `--base-url`, and with `azd` after a deploy | Passed locally with `--base-url` and the two error paths; the `azd` path is not yet run | 2026-12-13 | `a656b56` | local run |
| 24 | Module 04: custom connector imports from `out/connector/` and GetAsset works as a tool | Real run | **Not yet proven** | | | |
| 25 | Module 04: agent flow reads `fhw_ApprovalLimitEur` and responds within 100 seconds | Real run | **Not yet proven** | | | |
| 26 | Module 04: whether a Copilot Studio trial alone can run a custom connector tool (task 5 label) | Real run on a trial | **Not yet proven** | | | |
| 27 | Module 04: what the REST API tool (preview) creates in the solution | Real run | **Not yet proven** | | | |
| 28 | Sample data in `src/data` agrees with the asset API data and the approval rule | `pytest` (`test_sample_data.py`), local and CI | **Proven in CI** | 2026-12-03 | `a656b56` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47154418942) |
| 29 | Module 05: the CSVs import into the three tables with the table **Import data** command, lookups mapped | Real run | **Not yet proven** | | | |
| 30 | Module 05: security roles limit an Employee-only user to their own requests | Real run with a second test user | **Not yet proven** | | | |
| 31 | Module 05: whether Dataverse knowledge answers respect the chatting user's roles (C05.3) | Real run with two test users | **Not yet proven** | | | |
| 32 | FernhollowCore packs and imports with the third variable `fhw_ProcurementApprovers` | CI pack, then a real import | Pack: passes in CI, contents of the zip not inspected. Import: **not yet proven** | 2026-12-03 | `a656b56` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47154418942) |
| 33 | Module 06: approval after "Respond to the agent" updates the row and emails the requester | Real run | **Not yet proven** | | | |
| 34 | Module 06: Request for information form reaches the requester and the flow resumes | Real run | **Not yet proven** | | | |
| 35 | Module 06: Dataverse trigger with a Status = New filter starts the triage agent, and the credits charged per run | Real run, then the credit usage report | **Not yet proven** | | | |
| 36 | Module 06: whether event triggers work on a Copilot Studio trial (task 4 label) | Real run on a trial | **Not yet proven** | | | |

## B. One-time setup for the proof workflow (maintainer)

The workflow [proof.yml](../.github/workflows/proof.yml) signs in with OpenID Connect, so no passwords or secrets are stored in GitHub. You can also skip it and do part C by hand from your laptop.

### Power Platform

`needs-admin` for steps 1 and 2.

1. **App registration:**
   - In Entra ID, register an app, for example `fernhollow-kit-proof`.
   - Add a **federated credential**: GitHub Actions, this repo, entity type **Environment**, name `proof`.
2. **Application user:**
   - Add the app as an **application user** in the proof environment, with the System Administrator role.
   - Do this in the Power Platform admin center, or run `pac admin assign-user --application-user`.
3. **GitHub setup:**
   - Create a GitHub environment named `proof` (Settings, Environments) and add yourself as a required reviewer.
   - Add these environment **variables** (not secrets): `PP_ENVIRONMENT_URL`, `PP_APP_ID`, `PP_TENANT_ID`.

### Azure

1. **App registration and role:**
   - Use the same or a second app registration, with a federated credential for the `proof` environment.
   - Give it **Contributor** and **Role Based Access Control Administrator** on the subscription, or on a dedicated subscription. The template creates role assignments.
2. **GitHub variables:** add `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_SUBSCRIPTION_ID` and `AZURE_LOCATION` (for example `swedencentral`) to the `proof` environment.

Not confirmed yet: whether `pac auth create --githubFederated` works end to end with this setup (item 22).

## C. First live session checklist (step by step)

Do these in order. After each step, write the result in part D. If a step fails, copy the exact error into part D, then go on to the next independent step.

### Before you start

- [ ] **C0.1 Push and check CI.** Push the repo and wait for the **CI** workflow. Items 6 to 9 must be green first: the solutions must pack and Bicep must build. If a solution does not pack, fix it before you try to import.
- [ ] **C0.2 Pick an environment.** Pick a managed developer environment or a sandbox. Never production. Note its type.
- [ ] **C0.3 Install the tools on the laptop** (or use the proof workflow instead):
  - .NET SDK and `pac` (`dotnet tool install --global Microsoft.PowerApps.CLI.Tool`);
  - `azd`, which brings Bicep.

### Power Platform

- [ ] **C1 Import.** Run `./scripts/setup.ps1 -EnvironmentUrl <url>`.
  - **Record:** did Core import? Did Agents import? Did `pac copilot publish` work? (items 10, 11, 13)
- [ ] **C2 Check the agent.**
  - Open Copilot Studio and check that "Fernhollow Help" appears.
  - Check that the instructions, the three conversation starters, and the topics Conversation Start, Greeting and Escalate are there.
  - Screenshot each.
- [ ] **C3 Knowledge and smoke questions.**
  - Upload the five files from `src/knowledge/`. Wait for "Ready".
  - Ask these in the test pane: Q02 (leave carry-over), Q12 (lost phone), Q17 (3,000 EUR purchase).
  - **Record** the answers and citations. (item 12)
- [ ] **C4 Real export round trip.** This tells us how far the hand-written source is from a real export.
  - Export and unpack the solution:

    ```powershell
    pac solution export --name FernhollowAgents --path out/real.zip
    pac solution unpack --zipfile out/real.zip --folder out/real-agents
    ```

  - Compare `out/real-agents` with `src/solutions/FernhollowAgents`.
  - Commit the real export over the hand-written source in a PR named `fix: replace hand-written agent source with real export`.
  - Note the differences in part D.
- [ ] **C5 Agent evaluation.**
  - Create a test set in the Evaluation tab from `eval/test-set.csv`. Note the exact import format Copilot Studio wants.
  - Run it.
  - Record it with `eval/results/run-template.md`. (item 20)
- [ ] **C6 Solution Checker.** In the maker portal (Solutions, FernhollowAgents, Solution checker), or with `pac solution check`. **Record** the findings. (item 21)
- [ ] **C7 Teardown.**
  - Run `./scripts/teardown.ps1 -EnvironmentUrl <url>`.
  - **Record** what remained (item 14).
  - Then run setup again, so the environment is ready for module work.

### Azure

- [ ] **C8 Deploy the free profile.**
  - Run:

    ```powershell
    azd auth login
    azd env new fhw-proof
    azd env set DEPLOYMENT_PROFILE free
    azd up
    ```

  - **Record:** did provision, deploy and the postprovision hook each succeed? (items 15, 16)
  - If the hook fails with 403, wait 5 minutes for the role assignment, then run `python scripts/index_knowledge.py`.
- [ ] **C9 Test the asset API.**
  - Check health: `curl <ASSET_API_BASE_URL>/health`
  - Get the function key:

    ```powershell
    az functionapp keys list -g <rg> -n <func>
    ```

  - Look up an asset: `curl -H "x-functions-key: <key>" <ASSET_API_BASE_URL>/assets/FHW-104233`
  - **Record** both responses. (item 17)
- [ ] **C10 Check the search index.** In the Azure portal, open Search service, Indexes, `fernhollow-policies`. Search for `carry over`. **Record** the document count. (item 16)
- [ ] **C11 Tear down free.** Run `azd down --force --purge`. **Record** whether anything is left in the resource group. (item 18)
- [ ] **C12 Optional: payg profile.**
  - Run:

    ```powershell
    azd env set DEPLOYMENT_PROFILE payg
    azd env set AZURE_BUDGET_EMAIL <you>
    azd up
    ```

  - **Record** the model deployment and the budget. Then run `azd down --force --purge`. (item 19)
- [ ] **C13 Optional: proof workflow.** If part B is set up, run the **Real environment proof** workflow and record the run link. (item 22)

### After the session

- [ ] **C14 Update this page.** Update part A, with each row's status, date, commit and evidence link, and the README badge "Real environment proof" (`not yet run` → the date).

## D. Results log

Add newest first. Never delete old entries.

| Date | Step | Result | Commit | Notes and evidence |
|---|---|---|---|---|
| 2026-12-03 | C0.1 | Passed: all CI jobs green, items 6 to 9 included | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562), [Docs run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47033401159) |

## E. Known risks for the first import

These come from writing the solution by hand. They are the first things to look at if the import fails:

- **Missing system topics.** The agent has only three topics. Real exports include system topics such as Fallback, On Error and End of Conversation. Copilot Studio may add defaults, or the import may complain.
- **No `RootComponents` entries.** `Solution.xml` has no `RootComponents`, matching the real Microsoft samples we read. If the import does not pick up the bot, this is the first suspect.
- **Escalate topic shape.** The Escalate topic uses the `OnEscalate` trigger with trigger phrases. This shape is from memory of real exports, not copied from one.
- **Settings file timing.** Environment variables are set by the deployment settings file on the Core import. If `pac` refuses a settings file for a solution with no connection references, import Core without `--settings-file` and set the values in the UI.
- **Publish syntax.** The `pac copilot publish --bot <schema name>` syntax is not confirmed. The script falls back to a manual publish.
