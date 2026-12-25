# 15. Governance: zones, data policies and inventory

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `needs-admin` | 3 h | AB-100 | 13 |

**What you will build:** the rules for a company with many agents. You review an inventory, test a data policy on paper, set it up in your own tenant, and write a one-page operating model.

**You know it worked when:** you can answer three questions in ten minutes: which agents do we have, who owns them, and what can they reach?

**What you will be able to do:**

- divide agents into three zones by risk;
- write a data policy and predict what it will break;
- use environment groups, sharing limits and routing;
- run a small Center of Excellence without extra tools.

**Before you start:** Python 3.12 or newer for task 2. For tasks 3 to 5 the role **Power Platform administrator** in your **own** test tenant. Never practise in a company tenant.

**Short on time?** Do tasks 1, 2 and 6 (1 hour 20 minutes). They need no tenant.

> **New here?** Fernhollow Wind Services is the made-up company of this course. **Fernhollow Help** is its agent for IT, HR and purchasing questions. Unknown word? Look in the [glossary](../../docs/glossary.md).

## 1. The idea in plain words

A city lets people cook at home without asking anyone. A food stall needs a permit. A restaurant gets inspections. The rule follows the **risk**, not the size of the kitchen.

Good governance is the same. Most agents are small and personal, so making one must be easy. A few reach many people or sensitive data, so they need a permit and inspections.

If everything needs a permit, people cook in secret. If nothing does, somebody gets sick.

## 2. Architect depth

> Read "Three zones" and "Data policies" before the tasks. The rest can wait.

### Three zones

Microsoft suggests [three zones](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/sec-gov-phase2) (2026-11-04). This is how Fernhollow uses them:

| | **1. Personal** | **2. Team** | **3. Company** |
| --- | --- | --- | --- |
| Who builds | Everyone | Trained makers | The platform team |
| Where | Own developer environment, Agent Builder | `fhw-team` | `fhw-test`, `fhw-prod` |
| Data | Only what the user can already read | Approved sources | As the threat model allows |
| Sharing | Few people | One department | Everyone |
| Before go-live | Nothing | Owner and a short review | Evaluation, security review, release (module 14) |

An **environment** is a separate container for agents, apps and data. Each tenant has one **default** environment that all employees share, so a company agent does not belong there.

An agent can move up. The zone of an agent is decided by its data and its audience, not by who built it.

### Four controls, from wide to narrow

1. **Environment strategy.** Where can things be built? With **environment routing** a new maker lands in their own managed developer environment, not in the shared default one.
2. **Data policy.** Which connectors may be used, and which together?
3. **Environment groups.** One set of rules for many environments: sharing limits, solution checker, transcripts, models. When you publish a rule, a local admin cannot change it.
4. **Agent settings.** Sign-in, channels, moderation.

Set the wide ones first. They need the least work for each agent.

### Data policies, old and new

| | **Data policy** (classic) | **Advanced connector policy** |
| --- | --- | --- |
| Idea | Three groups: business, non-business, blocked | A list of what is allowed. All else is blocked |
| Covers | All connectors, HTTP, custom connectors, Copilot Studio features | Certified connectors and MCP connectors only |
| Scope | Tenant or environments | An environment or an environment group |
| New connector appears | Goes to the default group | Blocked |

Fernhollow has two custom connectors, so it still needs the classic policy. You can run both. Then the stricter rule wins ([source](https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies), 2026-11-21). Older texts say "DLP policy" for a data policy.

**The rule behind the groups:** one agent may use connectors from one group only. Business and non-business do not mix. A connector that the policy does not name goes to the default group. At Fernhollow that is non-business in the tenant policy, and blocked in the production policy.

**Copilot Studio features are in the list too.** The admin center shows them as connectors:

| To stop this | Block this name |
| --- | --- |
| Agents without sign-in | Chat without Microsoft Entra ID authentication in Copilot Studio |
| Event triggers, and evaluation with a signed-in account | Microsoft Copilot Studio |
| Publishing to a website or own app | Direct Line channels in Copilot Studio |
| Telemetry to Application Insights | Application Insights in Copilot Studio |

The second row is a trap. "Microsoft Copilot Studio" sounds like the whole product. Block it, and Fernhollow Request Triage stops. That is the agent that starts by itself when a request arrives (module 06).

### Sharing limits

They work only in Managed Environments, can take an hour, and do **not** remove people who already have access ([source](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-sharing-limits), 2026-12-19). A maximum number of viewers works only when sharing with security groups is off.

### What Managed Environments cost

Each active user needs a premium licence or a paid meter. From February 2027 a user without one cannot open apps there ([source](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing), 2026-12-12). Count the users before you switch it on for everyone.

### One place to see all agents

- **Power Platform admin center, Manage, Inventory:** all agents, apps and flows. New items appear within 15 minutes. You can download the list and **block** a published agent. Blocking can be undone.
- **Microsoft Agent 365:** also agents from other platforms, with risk signals. It has its own licence for each user.
- **CoE Starter Kit:** Microsoft no longer maintains it. Do not start with it now ([source](https://learn.microsoft.com/en-us/power-platform/guidance/coe/starter-kit), 2026-08-29).

## 3. How it fits

```mermaid
flowchart TB
  maker([Maker with an idea]) --> route[Environment routing]
  route --> z1[Zone 1: own developer environment]
  z1 -- "others want it" --> intake{Intake:<br/>data? audience? owner?}
  intake --> z2[Zone 2: team environment]
  intake --> z3[Zone 3: test and production]
  policy[Data policy] -.-> z1 & z2 & z3
  group[Environment group rules] -.-> z1 & z2 & z3
  z1 & z2 & z3 --> inv[(Inventory)]
  inv -- monthly review --> act[Keep, fix, move, block]
```

## 4. Tasks

### Task 1: Review an inventory

**Cost:** `free-tier` · **Time:** 25 min

[sample-inventory.csv](../../src/governance/sample-inventory.csv) is an invented list of 12 agents on 25 December 2026. A real download has other column names, and use is on a different page.

1. Open it in Excel, or read it on GitHub.
2. Open [people.csv](../../src/data/people.csv). It is the list of people who work at Fernhollow today.
3. Decide for each agent: **keep**, **fix**, **move** or **block**. Write one reason.
4. Choose the one that you act on first.

<details markdown="1">
<summary>One possible answer (open it after you wrote yours)</summary>

| Agent | Decision | Reason |
| --- | --- | --- |
| Supplier Hotline | **Block today** | Its owner has left, and anybody with the link can use it |
| Old Onboarding Bot | Block, then delete after 30 days | Its owner has left, and nobody uses it |
| Expense Buddy | Fix, then move | Shared with the whole organisation from the default environment |
| Turbine Fault Helper | Move | Useful, but a team agent does not belong in the default environment |
| Summer Party Planner | Block | No sessions in 90 days, and the party is over |
| Meeting Helper | Ask the owner | No sessions in 90 days. Zone 1, so no hurry |
| The other six | Keep | An owner, the right place, and a fitting audience |

</details>

**Verify:** two agents have an owner who is not in `people.csv`. One of them, Supplier Hotline, is also open to anybody with the link, so you act on it first. The busiest agent is not the most urgent one.

**Discuss:** "Turbine Fault Helper" is in the wrong place, and 265 sessions show that people need it. What do you say to its owner?

### Task 2: Test a policy on paper

**Cost:** `free-tier` · **Time:** 25 min

1. Read [data-policy.json](../../src/governance/data-policy.json). The production policy blocks everything that is not listed.
2. Check the real agents, then the risky example:

   ```powershell
   python scripts/check_agents.py policy
   python scripts/check_agents.py policy src/governance/example-risky-agent.json
   ```

   Both real agents say `ok`. Mailbox Helper has three findings. The one about "Chat without Microsoft Entra ID authentication" comes from `"sign_in": false` in its file.
3. A team wants to send requests to **Trello**. Make a copy:

   ```powershell
   New-Item -ItemType Directory -Force out | Out-Null
   Copy-Item src/governance/agents.json out/agents-trello.json
   ```

   Open the copy. Paste this line directly under the first `"tools": [`, which belongs to Fernhollow Help:

   ```json
   {"name": "Create a card", "connector": "Trello", "sends_out": true, "person_confirms": true},
   ```

4. Before you check, predict the findings. The rule in section 2, "Data policies", is enough. Then run:

   ```powershell
   python scripts/check_agents.py policy out/agents-trello.json
   ```

**Verify:** you predicted two findings with two different reasons. You can explain why "mixed groups" is a problem although Trello is not blocked in the tenant policy.

### Task 3: Create the policy

**Cost:** `needs-admin` · **Time:** 30 min

1. In the [Power Platform admin center](https://admin.powerplatform.microsoft.com) open **Security**, **Data and privacy**, **Data policy**. Create a policy.
2. **Scope it to one test environment.** A policy for the whole tenant can stop running flows within minutes.
3. Move the connectors from the baseline in `data-policy.json` to **Business**. Block the four names in `blocked`. "Fernhollow assets" and "Fernhollow vendor catalogue" are in your list only if you built them in modules 04 and 07.
4. Save. In Copilot Studio open a test agent in that environment. Set **Settings**, **Security**, **Authentication** to **No authentication**, and try to publish.

**Verify:** an error names your policy. If not, wait: it is usually active within an hour, and it can take up to 24. Change the agent back.

### Task 4: A group with rules

**Cost:** `needs-admin` · **Time:** 30 min

1. Open **Manage**, **Environment groups**. Create `Fernhollow makers`. Add one managed developer environment.
2. Open **Rules**. Set:
   - sharing agents with **Editor** permissions: off;
   - sharing agents with **Viewer** permissions: individuals only, at most 5;
   - **Solution checker enforcement**: Warn;
   - **Maker welcome content**: three sentences and a link to your rules.
3. Select **Publish rules**.
4. Open **Manage**, **Tenant settings**, **Environment routing**. Read it. Switch it on only in your own tenant, with this group as the target.

**Verify:** the settings of that environment are locked. Sharing an agent with a sixth person is refused.

### Task 5: Find and block an agent

**Cost:** `needs-admin` · **Time:** 20 min

1. Open **Manage**, **Inventory**. Filter for agents. Add the columns for environment type and owner.
2. Open one agent. Read the tabs **Overview**, **Connectors** and **Usage**.
3. Select a **published test agent**, then **Block**. Try to use it in Teams.
4. Unblock it.

**Verify:** you know how many minutes "stop this agent" takes, and who in a real company may do it at night.

### Task 6: One page for the whole company

**Cost:** `free-tier` · **Time:** 30 min

Write the operating model. One page, for people who do not know Power Platform:

1. **Zones:** the table from section 2 in your words.
2. **Intake:** at most five questions. For example: What problem? Who uses it? Which data? What happens when it is wrong? Who owns it next year?
3. **Time promise:** how fast you answer for each zone.
4. **Review:** what you check each month, and who comes.
5. **Numbers:** agents by zone, agents without an owner, evaluation pass rate, credits per agent, requests that no person had to touch.
6. **Help:** where makers ask questions.

**Verify:** a maker who reads it knows today what they may build without asking.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Block everything on day one | People use tools you cannot see | Open zone 1, strict zone 3 |
| Tenant-wide policy without a test | Working flows stop | One environment first, then wider |
| Block "Microsoft Copilot Studio" by its name | Triggers and evaluations stop | Block one feature by its own name |
| Owner is one person | They leave, nobody can change the agent | Owner and backup owner |
| Sharing limits as a repair | People who have access keep it | Remove old access yourself |
| Count agents as success | Many agents, little use | Count solved requests |
| A review board for each small agent | Months of waiting | Rules by zone, and a promised answer time |

## 6. Interview questions

1. *How do you govern hundreds of agents?* By zones. Defaults protect the small ones without work. People look only at those with sensitive data or a large audience.
2. *What is the difference between a data policy and Purview DLP?* A data policy decides which connectors may work together. Purview DLP looks at the content and its label. You may need both.
3. *A business team needs a blocked connector. What do you do?* I ask what they want to reach. Then a separate environment with its own policy, an approved alternative, or a clear no with a reason. In a few days, not months.
4. *Would you use advanced connector policies now?* For certified connectors, yes, because new ones start blocked. Custom connectors still need the classic policy, so I run both.
5. *What do you look at first in a tenant that you do not know?* The default environment, agents without sign-in, and agents without an owner.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-100 | Design governance, environment strategy, data policies and adoption for AI solutions |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Data policies for agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention) (2026-11-17)
- [Environment groups](https://learn.microsoft.com/en-us/power-platform/admin/environment-groups) (2026-12-12) and [their rules](https://learn.microsoft.com/en-us/power-platform/admin/environment-groups-rules) (2026-10-16)
- [Environment routing](https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing) (2026-12-14)
- [Inventory](https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory) (2026-12-23)
- [Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/overview) (2026-12-09)
