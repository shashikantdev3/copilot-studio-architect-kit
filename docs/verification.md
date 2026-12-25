# Verification

This page says what has been **proven**, how, and when. It also lists what still needs a real test.

> **Rule:** a row says "Proven" only with a date, a commit and evidence (a CI run, a workflow run or screenshots). Writing the code is not proof. Packing is not proof that it imports.

## A. Current status

**Last updated:** 2026-12-25 (rows 45 to 78 are new, for modules 07 to 16). The proofs below are for the commit in each row. Changes after that commit need a new CI run. **Real environment proof:** not yet run. **CI:** all jobs are green on `main` at `0af1ade` ([CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351), 2026-12-24). CI evidence below links this run.

| # | Item | How it is checked | Status | Date | Commit | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Asset API unit tests pass | `pytest`, local and CI | **Proven in CI** | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 2 | Repo checks (labels, secrets, env URLs, style) | `scripts/check_repo.py`, local and CI | **Proven in CI** | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 3 | Knowledge split into search documents | `index_knowledge.py --dry-run` | **Proven in CI** (dry run), 37 sections locally | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 4 | Solution XML, JSON and CSV files parse | Python parsers, local and CI | **Proven in CI**, YAML included | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 5 | Setup and teardown scripts parse | PowerShell parser, `bash -n` | Passed locally (not part of CI) | 2026-12-24 | `0af1ade` | local run |
| 6 | Both solutions pack | `pac solution pack` (pac 2.16.1, Windows, portable copy); also in CI | **Proven in CI:** both solutions pack. The contents of the new zips were not inspected (the older zips were, at `95976b7`). Packing is not proof of import (items 10 and 11) | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 7 | Bicep builds and lints | `bicep build` and `bicep lint` (Bicep 0.49.2, portable copy); also `az bicep build` in CI | **Proven in CI:** `az bicep build`. `bicep lint` passed locally only, with no warnings. This proves syntax and types, not that Azure accepts the deployment | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 8 | Markdown lint and links | markdownlint, lychee in CI | **Proven in CI** | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 9 | Docs site builds | MkDocs in CI | **Proven in CI**, and the [site](https://shashikantdev3.github.io/copilot-studio-architect-kit/) is live | 2026-12-24 | `0af1ade` | [Docs run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107387) |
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
| 28 | Sample data in `src/data` agrees with the asset API data and the approval rule | `pytest` (`test_sample_data.py`), local and CI | **Proven in CI** | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 29 | Module 05: the CSVs import into the three tables with the table **Import data** command, lookups mapped | Real run | **Not yet proven** | | | |
| 30 | Module 05: security roles limit an Employee-only user to their own requests | Real run with a second test user | **Not yet proven** | | | |
| 31 | Module 05: whether Dataverse knowledge answers respect the chatting user's roles (C05.3) | Real run with two test users | **Not yet proven** | | | |
| 32 | FernhollowCore packs and imports with the third variable `fhw_ProcurementApprovers` | CI pack, then a real import | Pack: passes in CI, contents of the zip not inspected. Import: **not yet proven** | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 33 | Module 06: approval after "Respond to the agent" updates the row and emails the requester | Real run | **Not yet proven** | | | |
| 34 | Module 06: Request for information form reaches the requester and the flow resumes | Real run | **Not yet proven** | | | |
| 35 | Module 06: Dataverse trigger with a Status = New filter starts the triage agent, and the credits charged per run | Real run, then the credit usage report | **Not yet proven** | | | |
| 36 | Module 06: whether event triggers work on a Copilot Studio trial (task 4 label) | Real run on a trial | **Not yet proven** | | | |
| 37 | People, approval bands, security roles, prices and evaluation answers agree with the policies | `pytest` (`test_sample_data.py`), local and CI | **Proven in CI** | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 38 | Solution source is consistent: names, parents and topic links | `scripts/check_repo.py solutions`, local and CI | **Proven in CI** | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 39 | Asset API loads on Python 3.14 with the locked packages | CI import test | **Proven in CI:** the app loads and its routes are found. Running in Azure is item 17 | 2026-12-24 | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351) |
| 40 | Module 05: the agent flow identity can set the Asset and Vendor lookups, and write but not read the two note columns | Real run | **Not yet proven** | | | |
| 41 | Module 05: the flow assigns the new row to the requester, who then sees it and cannot change Status | Real run with a second test user | **Not yet proven** | | | |
| 42 | Module 06: whether Basic User plus Fernhollow Agent Service is enough for the Dataverse trigger (Callback Registration table) | Real run | **Not yet proven** | | | |
| 43 | Module 04: the **Check my device** topic refuses a tag of another person, and the planner cannot call GetAsset directly | Real run | **Not yet proven** | | | |
| 44 | Module 06: the trigger gives the Asset lookup as a row ID, and Get a row by ID returns the asset tag | Real run | **Not yet proven** | | | |
| 45 | Module 07: the vendor MCP server follows the protocol, refuses bad input and agrees with `src/data/vendors.csv` | `pytest` (`test_mcp_server.py`), and calls to the server on a laptop with both protocol generations, from our own client and from the official Python SDK (`mcp` 2.3.0) | Passed locally | 2026-12-25 | not committed yet | local run |
| 46 | Module 07: Copilot Studio connects to the vendor MCP server and lists its two tools (Microsoft does not document which MCP version Copilot Studio uses) | Real run | **Not yet proven** | | | |
| 47 | Module 07: whether an MCP tool offers **Maker-provided credentials** | Real run | **Not yet proven** | | | |
| 48 | Module 07: `/api/mcp` on the Function app answers with the key of the `vendor_mcp` function and gives 401 without it | Real run after `azd deploy` | **Not yet proven** | | | |
| 49 | Module 08: the two child agents and the connected procurement agent answer the 16 routing questions with one answer each | Real run with [routing-set.csv](../eval/routing-set.csv) | **Not yet proven** | | | |
| 50 | Module 08: how a hand-over to a child or connected agent is billed | Real run, then the credit usage report | **Not yet proven** | | | |
| 51 | Module 09: the identity lab shows what the page says | `pytest` (`test_identity_lab.py`) and local runs of all five commands | Passed locally | 2026-12-25 | not committed yet | local run |
| 52 | Module 09: **Get my profile (V2)** returns the second user with end-user credentials and the maker with maker-provided credentials | Real run with two test users | **Not yet proven** | | | |
| 53 | Module 09: manual sign-in with federated credentials works on a copy of the agent | Real run | **Not yet proven** | | | |
| 54 | Module 10: the request writer installs from `declarativeAgent.json` and behaves as described | File checks with `pytest` (`test_m365_agent.py`), then a real run | File checks: passed locally on 2026-12-25. Real run: **not yet proven** | | | |
| 55 | Module 10: Fernhollow Help answers a second user in Teams and in Microsoft 365 Copilot | Real run with two test users | **Not yet proven** | | | |
| 56 | Module 11: the search lab gives the numbers on the page, and each search document has a `url` for citations | `pytest` (`test_search_lab.py`) and local runs | Passed locally | 2026-12-25 | not committed yet | local run |
| 57 | Module 11: Copilot Studio accepts the keyword index `fernhollow-policies` and shows the `url` field as the citation (Microsoft's page describes a vector index) | Real run | **Not yet proven** | | | |
| 58 | Module 11: an own model with a chat completions address works in a prompt | Real run, `payg` | **Not yet proven** | | | |
| 59 | Module 12: `eval_report.py` applies the limits, and never says READY when a result is missing or unclear | `pytest` (`test_eval_report.py`) and local runs with made-up results | Passed locally | 2026-12-25 | not committed yet | local run |
| 60 | Module 12: the import files are accepted, and the script reads the real export (column names are not documented) | Real run | **Not yet proven** | | | |
| 61 | Module 12: with both privacy switches off, no message text reaches Application Insights | Real run | **Not yet proven** | | | |
| 62 | Module 13: `check_agents.py` finds the planted design errors and refuses typing errors | `pytest` (`test_check_agents.py`) and local runs | Passed locally | 2026-12-25 | not committed yet | local run |
| 63 | Module 13: how the agent answers the three example attacks, and whether `JailbreakDetected` is set | Real run | **Not yet proven** | | | |
| 64 | Module 13: the transcript switches and the Protection status column look as described | Real run | **Not yet proven** | | | |
| 65 | Module 14: `check_settings.py` finds missing values, placeholders, wrong forms and a shared test address | `pytest` (`test_check_settings.py`) and local runs | Passed locally | 2026-12-25 | not committed yet | local run |
| 66 | Module 14: a managed export of both solutions imports into a second environment | Real run | **Not yet proven** | | | |
| 67 | Module 14: `release.yml` runs from build to production, including the evaluation gate and the hash check | Real run (maintainer) | **Not yet proven.** Only the YAML form was checked | | | |
| 68 | Module 14: Pipelines deploy both solutions, and refuse production before test | Real run | **Not yet proven** | | | |
| 69 | Module 15: `check_agents.py policy` finds blocked and mixed connectors, and the sample inventory matches the page | `pytest` (`test_check_agents.py`) and local runs | Passed locally | 2026-12-25 | not committed yet | local run |
| 70 | Module 15: the data policy with these connector names stops an agent without sign-in | Real run | **Not yet proven** | | | |
| 71 | Module 15: published group rules lock the setting, and a sixth viewer is refused | Real run | **Not yet proven** | | | |
| 72 | Module 16: the credit calculator gives the numbers of the cost model | `pytest` (`test_credit_model.py`), local | Passed locally. CI runs it with the next PR | 2026-12-25 | not committed yet | local run |
| 73 | Supply chain: Bicep and lychee are checked by hash, packages come only as wheels, `azd` has a fixed version, zizmor reads the workflows | CI, first run with the next PR | **Partly:** zizmor 1.33.1 reads all workflows on a laptop and finds nothing (without its online checks). The changed CI jobs have not run | 2026-12-25 | not committed yet | local run |
| 74 | No secrets in the files or in the Git history | A search with 13 patterns over 9 commits (261 stored files) and all files on disk | Passed locally: nothing found. A pattern search cannot find every kind of secret | 2026-12-25 | `0af1ade` and uncommitted files | local run |
| 75 | No known vulnerability in the 45 locked Python packages | [OSV database](https://osv.dev) | Passed: none found on this day | 2026-12-25 | not committed yet | local run |
| 76 | Module 01: the classic experience opens as described, and a new agent in the solution runs on the standard harness | Real run | **Not yet proven** | | | |
| 77 | The site builds with all new pages, and links to source files go to GitHub | MkDocs with `requirements-docs.txt` on a laptop | Passed locally. CI runs it with the next PR | 2026-12-25 | not committed yet | local run |
| 78 | The pages follow the rules of the newer Markdown linter (`markdownlint-cli2-action` v25.1.0) | CI, first run with the PR that changes the version | **Not yet proven:** only the new table rule was checked, with a small script | | | |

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
  - the versions in [module 00, task 3](../modules/00-setup/README.md#task-3-install-the-tools);
  - `azd` brings its own Bicep.

### Power Platform

- [ ] **C1 Import.** Run `./scripts/setup.ps1 -EnvironmentUrl <url>`.
  - **Record:** did Core import? Did Agents import? Did `pac copilot publish` work? (items 10, 11, 13)
- [ ] **C2 Check the agent.**
  - Open Copilot Studio and check that "Fernhollow Help" appears.
  - Check that the instructions, the three conversation starters, and all eleven topics are there. If a topic shows an error, copy it.
  - Screenshot each.
- [ ] **C3 Knowledge and smoke questions.**
  - Upload the seven files from `src/knowledge/` (not `README.md`). Wait for "Ready".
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
  - The hook waits up to 10 minutes for the role assignment. If it still fails, run `azd hooks run postprovision` later and record the error.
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
| --- | --- | --- | --- | --- |
| 2026-12-24 | C0.1 | Passed again after the data, security, setup and azd changes: all CI jobs green, with the new solutions check and the Python 3.14 import test | `0af1ade` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107351), [Docs run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/51560107387) |
| 2026-12-03 | C0.1 | Passed: all CI jobs green, items 6 to 9 included | `95976b7` | [CI run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47032848562), [Docs run](https://github.com/shashikantdev3/copilot-studio-architect-kit/actions/runs/47033401159) |

## E. Known risks for the first import

The solution was first written by hand. On 24 Dec 2026 we compared it again with real exports in Microsoft's [CopilotStudioSamples](https://github.com/microsoft/CopilotStudioSamples) and with the current docs. That is reading, not proof.

**Settled by the comparison:**

- **System topics.** The agent now has the standard system topics, in the shape of a real export.
- **`RootComponents` is empty.** Real exports of agent solutions look the same.
- **Escalate topic.** `OnEscalate` with trigger phrases is the real shape. The two properties we missed are added.
- **Commands.** `pac copilot publish --bot <schema name>`, `pac solution import --settings-file` and `pac copilot delete --confirm` are in the docs. Teardown did not pass `--confirm` before, so it would have failed.

**Still open. Look here first if something fails:**

- **Settings file on Core.** Core has environment variables and no connection references. If `pac` refuses the settings file, import Core without `--settings-file` and set the values in the UI.
- **Import of choice, yes/no and lookup columns** from the CSV files (item 29).
- **The asset API on Python 3.14.** Azure lists the version as supported for Flex Consumption. We have not deployed it (items 15 and 17).
- **Your region.** The model in the `payg` profile (`gpt-5.4-mini`) and the free search tier are not in every region. If `azd up` reports missing capacity or quota, try another region or set `AZURE_CHAT_MODEL` and `AZURE_CHAT_MODEL_VERSION`.
