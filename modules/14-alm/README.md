# 14. ALM: from development to production

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `trial` `needs-licence` `needs-admin` | 4 h | AB-620, AB-100 | 12 |

**What you will build:** a release path for Fernhollow Help: development, test, production. The same tested files travel, the settings change, and a number plus a person decide.

**You know it worked when:** you can change one sentence in development and say exactly what happens before an employee sees it.

**What you will be able to do:**

- explain managed and unmanaged solutions with an example;
- keep settings outside the solution, and check them before an import;
- list what does **not** travel with a solution;
- choose between Pipelines and GitHub Actions.

**Before you start:** Python 3.12 or newer for tasks 1 and 2. Module 00 (imported solution) for tasks 3 and 4.

**Short on time?** Do tasks 1, 2 and 3 (1 hour 10 minutes).

**ALM** means application lifecycle management: the way from an idea to production, and to the end of life.

> **New here?** Fernhollow Wind Services is the made-up company of this course. **Fernhollow Help** is its agent for IT, HR and purchasing questions. Unknown word? Look in the [glossary](../../docs/glossary.md).

## 1. The idea in plain words

A restaurant tries a new dish in the kitchen. Then the staff eat it. Only then it goes on the menu. Nobody changes the recipe at the guest's table.

- **Development** is the kitchen. You change things there, and only there.
- **Test** is the staff meal. Real conditions, no guests.
- **Production** is the menu.

Two rules make this work. The dish that was tested is the dish that is served: you **move the same files**, you do not build them again. And the table number is not part of the recipe: **settings stay outside**.

For an agent, more things count as a change than people expect. New instructions, a new policy file, a new tool, **and a new model** are all releases.

## 2. Architect depth

> On a first read you can skip this section. Come back before task 5.

### Unmanaged and managed

| | **Unmanaged** | **Managed** |
| --- | --- | --- |
| Like | A recipe draft | A sealed box |
| Used in | Development | Test and production |
| Can you export it again? | Yes | No |
| Remove it | The content stays behind | The content goes too |
| Change it there | Yes | Possible in some cases, but it makes a hidden layer on top that wins over your next release |

That hidden **unmanaged layer** is the classic reason for "I released it, and nothing changed". Managed Environments can block it.

### What does not travel

These need a hand, or a script, in each environment ([ALM guidance](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/alm), 2026-12-10):

- connections behind the connection references;
- Application Insights settings;
- manual authentication, and web channel security;
- channels, such as Teams;
- sharing with users.

Three small traps from the [export page](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export) (2026-11-27): comments are lost, a period in a topic name stops the export, and new flows or topics are missing unless you use **Add required objects**.

### Pipelines or GitHub Actions?

| | **Pipelines in Power Platform** | **GitHub Actions** |
| --- | --- | --- |
| Who runs it | A maker, with a few clicks | A developer |
| Source of truth | The development environment | Git |
| Review | Approval step (own host needed) | Pull request, plus approval |
| Same file in each stage | Yes, built in | Yes, if you build it that way (we do) |
| Target environments | Must be Managed Environments | Any |
| Go back | Deploy an older version, if the admin allows it | Revert in Git, raise the version, release |
| Good for | Maker teams, many small solutions | Teams with pro-code parts, such as this repo |

Both are fine. Two at the same time for one solution are not.

Since October 2026 admins get a notice when a pipeline deploys to an environment that is not managed. After 30 days it is blocked. One extension of 30 days is possible ([source](https://learn.microsoft.com/en-us/power-platform/alm/pipelines), 2026-11-07).

### The pipeline itself can be attacked

A release workflow has rights in production, so it is a target. An attacker can change a small tool that your workflow downloads. What we do in this repo, and what you can copy:

- **Fixed versions with a hash.** Each GitHub Action is pinned to a commit. Each Python package has a hash. A changed file stops the job.
- **A waiting period.** Dependabot proposes a new version only after 7 days. Bad releases are often found in the first days.
- **No stored password.** The workflow gets a token for a few minutes with OpenID Connect.
- **A checker for the workflows.** zizmor runs in CI and finds common mistakes, such as too many rights.

The list with what is not covered is in [SECURITY.md](../../SECURITY.md).

### Three more ways to know by name

- **Dataverse Git integration** connects a development environment to Git without export. It works with Azure DevOps only.
- **Copilot Studio extension for VS Code:** clone an agent, edit it as text, push it back. The push goes straight to that agent, so use it in development.
- **Copilot Studio CLI** (preview): the same idea for scripts.

### Two solutions, one order

Fernhollow has **Core** (tables, roles, variables) and **Agents**. Core goes first. The agent changes each week, the tables do not ([ADR 0005](../../docs/architecture/adr/0005-two-solutions-and-source-format.md)). Do not make more solutions than you can release separately.

### Going back

You cannot simply import the old file: a lower version is refused unless a pipeline setting allows it. So plan two things:

1. **Stop:** who removes the agent from the channel, in minutes, and what do users see?
2. **Fix forward:** revert the change in Git, raise the version number, release again.

## 3. How it fits

```mermaid
flowchart LR
  dev[Development<br/>unmanaged] -- export, unpack --> git[(Git)]
  git -- pull request, CI --> main[main]
  main --> build[Build once<br/>managed files + hash]
  build -- test settings --> test[Test]
  test -- 38 questions --> gate{Limits met?}
  gate -- no --> dev
  gate -- yes --> person{Person approves?}
  person -- yes, same files,<br/>production settings --> prod[Production]
```

## 4. Tasks

### Task 1: Settings for three stages

**Cost:** `free-tier` · **Time:** 25 min

1. Make two files from the template. Git ignores both:

   ```powershell
   Copy-Item src/solutions/deployment-settings.template.json deployment-settings.test.json
   Copy-Item src/solutions/deployment-settings.template.json deployment-settings.prod.json
   ```

2. Check the first one. It has two findings:

   ```powershell
   python scripts/check_settings.py deployment-settings.test.json
   ```

3. Fill in invented values: `https://func-test.example.com/api` and `procurement@fernhollow.example`. Do the same in the production file, but "forget" to change the address.
4. Compare them:

   ```powershell
   python scripts/check_settings.py deployment-settings.prod.json --other deployment-settings.test.json
   ```

5. Repair the production file and check again.

**Verify:** step 4 finds that production would use the test system. After step 5 it says `ok`. This error is common, and nobody sees it in a review of the agent.

### Task 2: The gate

**Cost:** `free-tier` · **Time:** 10 min

A gate must stop a release without a discussion.

1. Run the made-up evaluation from module 12, then ask PowerShell for the exit code:

   ```powershell
   python scripts/eval_report.py report eval/examples/made-up-results.csv; $LASTEXITCODE
   ```

2. Find the job `gate` in [release.yml](../../.github/workflows/release.yml). See which job needs it.

**Verify:** the code is `1`, and you can explain what the workflow does with it. A pipeline does not read the text. It reads that number.

### Task 3: Look inside a sealed box

**Cost:** `trial` · **Time:** 35 min

1. In Copilot Studio open **…**, **Solutions**, **FernhollowAgents**. Use **Add required objects**.
2. Export it two times: once unmanaged, once managed. Or with the CLI:

   ```powershell
   pac solution export --name FernhollowAgents --path out/agents-unmanaged.zip --overwrite
   pac solution export --name FernhollowAgents --path out/agents-managed.zip --managed --overwrite
   ```

3. Open both files as folders. Compare `solution.xml`: find `<Managed>` and `<Version>`.
4. **With a second environment:** export FernhollowCore managed in the same way. Import Core, then Agents. Then try to change a topic in the imported agent.
5. If the change was possible, open the solution, **Agents**, your agent, **⋮**, **Advanced**, **See solution layers**. Remove the unmanaged layer.

**Verify:** you can say which number in the file makes it managed. With step 5: the agent is back to the released version.

### Task 4: The list for the human part

**Cost:** `trial` · **Time:** 20 min

Do this after each first import into an environment. Copy the list to your notes and add a name and a date.

| # | Step | Check |
| --- | --- | --- |
| 1 | Create the connections and map them to the references | No tool shows "Connect" for the test user |
| 2 | Compare the knowledge list with development | Seven files, status Ready |
| 3 | Check **Authentication** | Authenticate with Microsoft |
| 4 | Set the Application Insights connection string of **this** stage | An event arrives in the right resource |
| 5 | **Publish**, add the Teams channel, share with the right group | A test user can open it, another cannot |
| 6 | Run the evaluation in **test** | READY, and the exports are saved |
| 7 | Ask one question in **production** as a normal user | Right answer, right citation |

**Verify:** a colleague can do it with only the list.

### Task 5: Release with GitHub Actions

**Cost:** `needs-admin` · **Time:** 60 min

> **This workflow has never been run.** It is checked for form only ([verification log](../../docs/verification.md), item 67). Expect to fix something, and please report it.

1. Read [release.yml](../../.github/workflows/release.yml) from top to bottom. The file is long because each step says what it does.
2. Prepare the sign-in for GitHub as in [verification.md, part B](../../docs/verification.md#b-one-time-setup-for-the-proof-workflow-maintainer). It uses OpenID Connect, so no password is stored. Give the app user access to three environments: build, test, production.
3. In your fork open **Settings**, **Environments**. Create `build`, `test` and `production` with the variables from the top of the workflow file. Add yourself as a **required reviewer** for `production`.
4. Raise `<Version>` in `src/solutions/FernhollowAgents/Other/Solution.xml` through a pull request.
5. Run **Release (manual)** with stage `test`.
6. Do the list from task 4. Save the two exports as `eval/results/release-<version>/facts.csv` and `behaviour.csv`, and merge them with a pull request. **The repo is public: use made-up data only.**
7. Run it again with stage `production`, the id of the test run, and the folder.

**Verify:** the workflow waits for your approval, and you can read the evaluation table before you click. The hash check says `OK` for both files.

### Task 6: The same with Pipelines

**Cost:** `needs-admin` `needs-licence` · **Time:** 60 min

1. In the [Power Platform admin center](https://admin.powerplatform.microsoft.com) open **Deployments**, **New custom host**. Use a production environment that is only for this.
2. In Power Apps open the host and play **Deployment Pipeline Configuration**.
3. Add the environments: one **Development**, two **Target**. Wait for **Validation Status: Success**.
4. Create a pipeline with two stages. For production, set **Previous Deployment Stage** to test. Without it, somebody can skip test.
5. Share the pipeline with the makers and give them the role **Deployment Pipeline User**.
6. In Copilot Studio open **Solutions**, **Pipelines**, and deploy FernhollowCore, then FernhollowAgents.

**Verify:** the run history shows both stages with the same version. Try production first: it must refuse.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| A quick fix in production | The next release seems to do nothing | Fix in development. Remove the unmanaged layer |
| Build again for production | You serve a dish nobody tested | One build, compare the hash |
| Test address in production settings | Real users change test data | `check_settings.py --other` |
| Forget the connections | Each tool fails after a green import | The list in task 4 |
| Agents before Core | Missing dependencies | Fixed order |
| Accept a new model without a test | Behaviour changes on a Tuesday | Treat it as a release. You can stay on the old default model for up to 30 days |
| "We can always go back" | The old version is refused | Practise stop and fix forward |

## 6. Interview questions

1. *Managed or unmanaged?* Unmanaged only where we build. Everything after that is managed, so there is one source and a clean removal.
2. *What do you do after an import that a pipeline does not?* Connections, Application Insights, channels, sharing, and one real question as a normal user.
3. *Pipelines or GitHub Actions?* It depends on who releases. Makers get Pipelines. A team with code and pull requests gets GitHub Actions. I do not mix them for one solution.
4. *How do you stop a bad agent from reaching production?* Fixed limits per risk group. The pipeline reads the result, not a person's opinion. Then a person approves.
5. *Production is wrong now. What do you do?* First stop: remove it from the channel. Then revert in Git, raise the version, test, release. I do not repair it in production.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-620 | Manage solutions, environments and deployment of agents |
| AB-100 | Design application lifecycle management for AI solutions |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [ALM strategy for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/alm) (2026-12-10)
- [Solutions in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-overview) (2026-12-22)
- [Export and import agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-solutions-import-export) (2026-11-27)
- [Pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines) (2026-11-07) and [custom host](https://learn.microsoft.com/en-us/power-platform/alm/custom-host-pipelines) (2026-06-22)
- [pac solution commands](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/solution) (2026-04-02)
