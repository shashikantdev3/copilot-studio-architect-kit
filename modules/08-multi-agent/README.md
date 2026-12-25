# 08. Multi-agent: child agents, connected agents and A2A

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `needs-licence` | 4 h | AB-620, AB-100 | 6 |

**What you will build:** Fernhollow Help becomes a front desk. An HR desk and an IT desk work inside it as child agents. Procurement gets its own agent and is connected.

**You know it worked when:** the 16 routing questions reach the right desk, the user gets one answer each time, and you can show with numbers whether the split helped.

**What you will be able to do:**

- say when to split an agent, and when not to;
- choose between a child agent, a connected agent and an outside agent;
- write instructions so that only one agent talks to the user;
- compare one agent with several, using the same test questions.

**Before you start:** modules 01, 02 and 04. Module 07 is helpful for the procurement agent.

**Short on time?** Do tasks 1 to 3 (1 hour 45 minutes).

> **New here?** Fernhollow Wind Services is the made-up company of this course. **Fernhollow Help** is its agent for IT, HR and purchasing questions. Unknown word? Look in the [glossary](../../docs/glossary.md).

## 1. The idea in plain words

Think of a hotel reception. For a small hotel, one good receptionist answers everything. A large hotel has a reception, a restaurant and a spa. The guest still talks to reception, and reception calls the right desk.

Agents work the same way. The **main agent** talks to the user. It can hand a part of the work to another agent, and gets a result back.

There are three kinds of helper:

| Helper | At the hotel | Use it when |
| --- | --- | --- |
| **Child agent** | A colleague behind the same desk | One team owns everything, and you want to group knowledge and tools |
| **Connected agent** | The spa, with its own manager | Another team owns it, publishes it, or other agents use it too |
| **Outside agent** | A taxi company | It was built on another platform |

**Start with one agent.** Each extra desk adds waiting time, tests and maintenance. Split only when you can name the reason.

## 2. Architect depth

> On a first read you can skip this section. Come back for task 5, where you decide.

### When to split

From the [official overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents) (2026-12-21):

- The **planner** is the part of the agent that chooses the next step. It starts to choose badly when it has more than about **30 to 40 choices** (tools, topics and agents). It can happen earlier when descriptions look alike.
- So fix the descriptions first. Splitting is the second step.

| Question | Child agent | Connected agent |
| --- | --- | --- |
| Where does it live? | Inside the main agent | On its own, in the same environment |
| Own model, sign-in and settings? | No | Yes |
| Own release and own channel? | No | Yes |
| Can several main agents use it? | No | Yes, if it has no connected agents itself |
| What does it know about the chat? | It always receives the context | You choose: **Pass conversation history to this agent** |
| Extra work | Little | Publish, share, test and govern a second agent |

### Limits that change a design

- **Citations can get lost** when an answer travels from one agent to another. Fernhollow promises a source with each policy answer, so our instructions ask each desk to name the policy file in its text.
- **Two levels only.** A main agent that has connected agents cannot itself be a connected agent.
- A connected agent must be **published**. After a change you publish it again.
- The main agent keeps **its own copy of the description** of a connected agent. Update it by hand.
- A main agent that uses Generic OAuth 2.0 sign-in cannot call a connected agent that needs sign-in.

### One voice

Without clear instructions, a helper answers the user directly, and then the main agent answers again. Microsoft's [guidance](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/multi-agent-patterns) (2026-11-24) gives a simple pattern:

1. The main agent is the only one that answers.
2. Each helper is told that it is a helper, and never replies to the user.
3. Each helper has its own knowledge. Two helpers never share a source.
4. The main agent waits for all results and writes one answer.
5. Words are strict: "NEVER", "ONLY". Polite words such as "please try to" lose against the platform's own instructions.

### Outside agents

| Connection | Status | Good to know |
| --- | --- | --- |
| **A2A** (Agent2Agent, an open standard) | Available | You enter the address of the agent, not the address of its "agent card" (a small file that describes it). Sign-in: none, API key or OAuth 2.0. The chat history is sent along |
| **Microsoft Foundry agent** | Preview | The Foundry agent needs its **Activity protocol** endpoint. It is off by default and can be turned on only with code. Without it you get an error 400 |
| **Fabric data agent**, **Microsoft 365 Agents SDK agent** | Preview | Same idea, own setup page |

**MCP or A2A?** MCP gives an agent a *tool*: you ask, it returns data, your agent thinks. A2A gives an agent a *colleague*: you hand over a task, it thinks for itself, and you cannot see how.

### Security

A helper can have rights that the main agent does not have. Then the front desk becomes a way around a rule. Ask for each helper: "Could a user get something through the main agent that they cannot get directly?" Give each helper only the tools for its own area, and keep approvals outside all of them (module 06).

### Cost

A helper runs its own planner, tools and knowledge, so one question can cost more steps. The [billing page](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) (2026-12-04) does not list a price for the hand-over itself (**not confirmed**, [verification](../../docs/verification.md) item 50). Measure it in task 5.

## 3. How it fits

```mermaid
flowchart TB
  user([Employee]) <--> main[Fernhollow Help<br/>main agent, one voice<br/>company info, requests, contacts]
  subgraph inside[Child agents, inside Fernhollow Help]
    hr[HR desk<br/>leave, overtime]
    it[IT desk<br/>devices, security]
  end
  main --> hr
  main --> it
  main -- connected --> proc[Fernhollow Procurement<br/>own agent, own owner]
  proc --> pol[(Purchasing policy)]
  proc --> mcp[Vendor MCP server<br/>module 07]
```

Procurement is connected, not a child, because another team owns it, it has its own tool, and buyers will later use it directly.

## 4. Tasks

### Task 1: Route on paper

**Cost:** `free-tier` · **Time:** 25 min

You play the planner. This finds bad descriptions before you build anything.

1. These are the four descriptions. Copy them to paper or to `docs/design/agents-<your-handle>.md` (make the folder if it is missing):

   | Desk | Description |
   | --- | --- |
   | HR desk | Answers questions about leave, overtime, call-outs and rest times at Fernhollow. Not for devices or purchases. |
   | IT desk | Answers questions about devices, access to systems, passwords and information security at Fernhollow. Not for leave or for buying rules. |
   | Procurement | Answers questions about buying goods, approval limits and vendors at Fernhollow. Not for device rules or leave. |
   | Main agent | Keeps contacts, phone numbers, how urgent something is, and raising a request. |

2. Show the 16 questions of [routing-set.csv](../../eval/routing-set.csv) without the answers:

   ```powershell
   Import-Csv eval/routing-set.csv | Format-Table id, question -Wrap
   ```

3. For each question write down who you would call: `hr`, `it`, `procurement`, `main` or `none`. Use only the descriptions. Some questions need two desks.
4. Now show the answers and compare. Ask a colleague to do the same:

   ```powershell
   Import-Csv eval/routing-set.csv | Format-Table id, expected_agents, why -Wrap
   ```

**Verify:** where you and your colleague differ, or the file disagrees, you improved a description. R05 and R06 contain a word from another desk. R10 and R11 need two desks.

### Task 2: Measure the single agent first

**Cost:** `needs-licence` · **Time:** 30 min

1. Count the choices of Fernhollow Help: tools, topics and agents.
2. Ask the 16 routing questions in the test pane, a new chat for each.
3. For each one note: right source or topic (yes or no), one answer (yes or no), source named (yes or no), and seconds until the answer. For R10 also count the steps in the activity map.

**Verify:** you have a table with 16 rows and a total. This is your baseline. If all 16 are right, a split will not improve quality. Continue to learn the method, and say so in your notes.

### Task 3: Two child agents

**Cost:** `needs-licence` · **Time:** 50 min

1. In Fernhollow Help open **Agents**, then **Add**, then **New child agent**. Name it `HR desk`.
2. Leave **When will this be used?** on **The agent chooses**. Paste the HR description from task 1.
3. Paste these instructions:

   ```text
   You are a helper of Fernhollow Help. NEVER reply to the user directly. ONLY return your findings to the main agent.
   Answer ONLY from your knowledge. Name the policy file in your result, for example "Source: hr-leave-policy.md".
   If your knowledge has no answer, return exactly: "No information found in HR policies."
   State safety rules (climbing, rest after call-outs) exactly as written. Do not soften them.
   ```

4. Under **Knowledge**, add `hr-leave-policy.md` and `hr-overtime-and-callout-policy.md` from `src/knowledge`. Save.
5. Do the same for `IT desk`: the IT description, the same instructions with "HR" changed to "IT", and the files `it-devices-and-access-policy.md` and `it-security-basics.md`.
6. **Remove these four files from the main agent.** Otherwise it answers alone and never calls a desk.
7. Add this block to the instructions of Fernhollow Help. Then replace `[HR desk]` and `[IT desk]`: delete the text, type `/` and choose the agent from the list.

   ```text
   You are the ONLY agent that talks to the user.
   1. Contacts, offices, urgency, purchases and requests: answer yourself.
   2. Leave, overtime and call-outs: call [HR desk]. Devices, access and security: call [IT desk]. Call every desk that the question needs.
   3. In each task write: "Return your findings only. Do not reply to the user."
   4. Wait for all results. Write ONE answer. Name the policy files the desks gave you.
   5. If neither you nor a desk finds an answer, say that Fernhollow has no information on this. NEVER invent a rule.
   ```

**Verify:**

- "How many leave days can I carry into next year?" shows **HR desk** in the activity map and gives one answer that names the policy.
- "Can I bring my dog to the office?" ends with "no information", not with an invented rule.
- "What is the phone number of the IT on-call team?" still gets an answer. The main agent gives it, without a desk.

### Task 4: Procurement as a connected agent

**Cost:** `needs-licence` · **Time:** 50 min

1. Open the **classic experience** (see [module 01, task 2](../01-first-agent/README.md#task-2-build-your-own-small-agent)). In the **FernhollowAgents** solution, create an agent `Fernhollow Procurement`.
2. Give it the Procurement description, the task 3 instructions (changed to procurement), the file `procurement-purchasing-policy.md`, and the vendor MCP server from module 07 if you built it.
3. In its **Settings**, check that **Let other agents connect to and use this one** is on. Set the same sign-in as Fernhollow Help.
4. **Publish** it.
5. In Fernhollow Help open **Agents**, **Add**, and select **Fernhollow Procurement** from the list. Check the description. Clear **Pass conversation history to this agent**: the task text is enough, and less data moves.
6. Remove the purchasing policy and the vendor server from Fernhollow Help. In its instructions take "purchases" out of line 1, and add to line 2: "Buying goods, approval limits and vendors: call" and the new agent.
7. Share Fernhollow Procurement with the people who use Fernhollow Help.

**Verify:**

- "Is vendor V-006 approved?" goes to Fernhollow Procurement.
- In the procurement instructions change "No information found in purchasing policies." to "Nothing in the purchasing policy." Do **not** publish. Ask Fernhollow Help "Can we lease a car?" and open the result of Fernhollow Procurement in the activity map: it still has the old sentence. Publish and ask in a new chat. Now it has the new one.

### Task 5: Compare, then decide

**Cost:** `needs-licence` · **Time:** 40 min

1. Ask the 16 questions again, exactly as in task 2.
2. Fill this table:

   | | One agent | With desks |
   | --- | --- | --- |
   | Right desk or source (of 16) | | |
   | Exactly one answer (of 16) | | |
   | Policy answers that name the source | | |
   | Middle value of the seconds to answer | | |
   | Steps in the activity map for R10 | | |

3. Decide: keep the desks, keep only Procurement, or go back to one agent.

**Verify:** your design file has the table and a decision of at most five sentences. "The numbers were the same, so I went back to one agent" is a good result.

### Task 6: Decide about two outside agents

**Cost:** `free-tier` · **Time:** 25 min

Fernhollow gets two offers. Answer in your design file. No build.

1. A crane supplier offers an agent over A2A that plans deliveries.
2. An internal team built a Foundry agent that reads turbine logs.

For each: what data would leave Fernhollow Help, who is responsible for its answers, how it signs in, whether the connection is in preview, and what the user sees when it is down.

If you want to try one, the steps are: **Agents**, **Add an agent**, then **A2A agent** or **Microsoft Foundry**. Use test data only.

**Verify:** each answer ends with yes, not yet, or no, and one condition.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Splitting because the diagram looks good | Slower answers, more tests, same quality | Measure first (task 2) |
| Main agent keeps the same files as the desks | The desks are never called | One source, one owner |
| Safety rules only in the main agent | A helper softens a rule | Repeat the rules that matter in each helper |
| Connected agent changed but not published | Main agent uses the old one | Publish, then test through the main agent |
| Only easy questions tested | Nobody sees the wrong guesses | Include questions with two areas and with none |

## 6. Interview questions

1. *When do you split an agent?* When the planner chooses badly even with good descriptions, or when a part needs its own owner, release, sign-in or users. I measure before and after.
2. *Child or connected?* Child for one team and one release. Connected when another team owns it, or more than one agent uses it.
3. *Users get two answers to one question. Why?* The helper replies directly and the main agent replies as well. Tell the helper to return results only, and tell the main agent that it is the only voice.
4. *MCP or A2A?* MCP for tools and data, where my agent does the thinking. A2A for handing a task to an agent on another platform that thinks for itself.
5. *What is the security risk of multi-agent?* A helper with more rights than the main agent. The user reaches data through the front desk that they could not reach directly. I check rights per helper and keep approvals with people.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-620 | Child agents, connected agents, orchestration instructions, testing |
| AB-100 | Multi-agent design, choosing A2A, MCP or native connection, governance |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Add other agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-add-other-agents) (2026-12-21)
- [Add a child agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-child-agent) (2026-11-18)
- [Connect to a Copilot Studio agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-copilot-studio-agent) (2026-12-22)
- [Connect to a Foundry agent (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-foundry-agent) (2026-12-21)
- [Connect over A2A](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-agent-agent-to-agent) (2026-11-18)
- [Multi-agent best practices](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/multi-agent-patterns) (2026-11-24)
- [MCP and A2A compared](https://learn.microsoft.com/en-us/agents/architecture/multi-agent-patterns) (2026-07-14)
