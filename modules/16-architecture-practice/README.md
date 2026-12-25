# 16. Architecture practice

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` | 4 h core. The principal extension takes 2 to 3 days | AB-100 | 12 to 13 |

**What you will build:** no new agent. You make a cost estimate, choose platforms for eight ideas, review a weak design, and explain a decision to a director on one page.

**You know it worked when:** another person can repeat your decision, with your reasons, and without you in the room.

**What you will be able to do:**

- estimate Copilot Credits and say which assumption matters most;
- choose between Copilot Studio, Microsoft 365 Copilot and Azure code, by criteria;
- find the serious problems in a design in 20 minutes;
- answer an interview question with assumptions, a choice and a trade-off.

**Before you start:** Python 3.12 or newer for task 1. Modules 01 to 04 help. No tenant is needed.

**Short on time?** Do tasks 1 to 3 (2 hours 15 minutes).

> **New here?** Fernhollow Wind Services is the made-up company of this course. **Fernhollow Help** is its agent for IT, HR and purchasing questions. Unknown word? Look in the [glossary](../../docs/glossary.md).

## 1. The idea in plain words

A doctor does not start with a medicine. First questions, then an examination, then a choice, then an explanation that the patient understands.

Architects are paid for the same four steps: **ask, check, decide, explain**. Most weak designs skip the first step. Most good designs that fail skip the last one.

## 2. Architect depth

> Read "Five questions" and "Which platform?" before task 2. The rest can wait.

### Five questions before any product name

1. Who uses it, where, and which licences do they have already?
2. What must be **exact**, and what may be "good enough"?
3. What happens when the answer is wrong?
4. Which systems does it read, and which does it change?
5. Who runs it next year?

### Which platform?

| If this is true | Start with |
| --- | --- |
| Users have Microsoft 365 Copilot, and the job is writing or finding | A declarative agent: instructions and knowledge inside Microsoft 365 Copilot (module 10) |
| It needs a process, approvals, Dataverse or many channels | Copilot Studio |
| You must control retrieval, model or tests in detail, and you have developers | Code on Azure ([sibling repo](https://github.com/shashikantdev3/azure-ai-architect-kit)) |
| A normal form or a flow solves it, and nobody needs to ask questions | **No agent.** The best answer more often than people think |

A mix is normal: a Copilot Studio agent in front, an Azure API behind (module 11).

### Which harness?

A **harness** is the engine that runs a Copilot Studio agent.

| Harness | Good for | Think about |
| --- | --- | --- |
| **Standard** | Fixed processes, topics, agent flows. This course | Free use for Microsoft 365 Copilot users applies here |
| **Microsoft Copilot** | Longer reasoning, skills, files. The default for new agents | No topics. Moving an agent there makes a new copy |
| **Customer Conversation** | Contact centres | Outside this course |

Our reasons are in [ADR 0004](../../docs/architecture/adr/0004-standard-harness-first.md). The choice has a date. Check it again in a year.

### A decision that lasts

An **architecture decision record** (ADR) has four parts: the situation, the options, the choice, the price you pay. The last part is the one that people leave out. If your ADR has no disadvantage, it is advertising.

## 3. How it fits

```mermaid
flowchart LR
  ask[Ask<br/>five questions] --> check[Check<br/>cost, risk, licences]
  check --> decide[Decide<br/>platform, ADR]
  decide --> explain[Explain<br/>one page]
  explain -- "new facts" --> ask
  decide --> review[Design review<br/>rubric]
  review --> decide
```

## 4. Tasks

### Task 1: Estimate the credits

**Cost:** `free-tier` · **Time:** 40 min

A **Copilot Credit** is the unit that Microsoft bills. A written answer (`generative_answer`) costs 2, a tool call (`agent_action`) costs 5.

1. Run the estimate for Fernhollow Help:

   ```powershell
   python scripts/credit_model.py
   ```

2. Read the second part. Which three assumptions change the result most?
3. Copy the model and change it for a new case: 600 employees, half of them active, 10 conversations each, and a tool call in **every** conversation.

   ```powershell
   New-Item -ItemType Directory -Force out | Out-Null
   Copy-Item src/governance/credit-model.json out/my-model.json
   ```

   Open the copy and change four numbers. Under `per_conversation`: `agent_action` to 1. Under `volume`: `employees` to 600, `active_share` to 0.5, `conversations_per_person` to 10. Leave `rates` as it is. Save, and run:

   ```powershell
   python scripts/credit_model.py out/my-model.json
   ```

4. Nobody knows today how many people will use it. Run it again with an `active_share` of 0.3 and of 0.7. These two results are your range.
5. Write three sentences for a manager: the range, the assumption you trust least, and how you will measure it.

**Verify:** step 3 shows 9.9 credits for each conversation, 27,207 a month and 2 packs. Step 4 gives about 16,000 to 38,000 a month.

### Task 2: Eight ideas, eight decisions

**Cost:** `free-tier` · **Time:** 45 min

Choose for each idea: declarative agent, Copilot Studio, Azure code, a mix, or no agent. Write one reason and one doubt.

1. Marketing wants help to write posts in the company style. All of them have Microsoft 365 Copilot.
2. Technicians report turbine damage by voice, with a photo, often without a network.
3. A daily list of devices whose warranty ends in 30 days.
4. Customers ask on the website when their maintenance visit is.
5. Engineers search 60,000 pages of manuals with many tables and drawings.
6. New employees get a guided first week with five forms and two approvals.
7. A lawyer wants each supplier contract compared with the standard contract.
8. The managing director wants "an agent like the others have".

<details markdown="1">
<summary>One possible answer (open it after you wrote yours)</summary>

| # | Choice | Why | Doubt |
| --- | --- | --- | --- |
| 1 | Declarative agent | Writing, licences are there | Who keeps the style guide current? |
| 2 | Not an agent first: an app that works offline | No network, no agent | A prompt can fill the form from the photo later |
| 3 | No agent: a scheduled flow | Fixed rule, fixed time | Does anybody read a daily list? |
| 4 | Copilot Studio, with real sign-in for customers | A channel and a lookup | Identity of customers is the hard part |
| 5 | Mix: Azure search, Copilot Studio in front | Tables and drawings need your own preparation | Is the built-in knowledge really not enough? Measure |
| 6 | Copilot Studio with agent flows | Approvals, and new people have many questions | Without the questions, forms and a flow are enough |
| 7 | Azure code, or a prompt with a lawyer who checks | High cost of an error | How do you test it? |
| 8 | A conversation | There is no problem yet | Ask what takes too long today |

</details>

**Verify:** at least one of your eight answers is "no agent". Compare with another person and find where your **assumptions** differ.

### Task 3: Review a weak design

**Cost:** `free-tier` · **Time:** 50 min

You get this from another team:

> **Contractor Welcome.** An agent on the public website helps contractors before they visit a wind farm. It uses "No authentication" so that it is easy. Knowledge: the site safety folder in SharePoint, and all PDF files that we found. It can look up a contractor's documents, send any document by email, and open the gate request. All tools use the project lead's account. We build in the production environment to save time. The instructions say: never show personal data. We tested it with ten questions, and it was very good. Cost: free, because we have Microsoft 365 Copilot. Go-live is Monday.

1. Take 20 minutes. List the problems. Mark each one **stop**, **fix soon** or **note**.
2. Score the design with the [capstone rubric](../../docs/capstone.md#2-the-design-review-rubric). Use the pass marks for **architect**.
3. Write the review for the team: first what is good, then at most three **stop** points, each with a way forward.

<details markdown="1">
<summary>What a reviewer should find (open it after your own list)</summary>

**Good:** it solves a real problem for one clear audience.

| Mark | Problem |
| --- | --- |
| **Stop** | Anybody can chat, the agent reads personal documents, and it can email them out. An instruction does not stop this (module 13) |
| **Stop** | All tools use one person's account, so every visitor gets the rights of the project lead |
| **Stop** | "All PDF files": nobody owns the content, and an old safety rule can hurt somebody |
| Fix soon | SharePoint knowledge needs a signed-in user. Visitors have no sign-in, so the safety folder will not answer |
| Fix soon | Built in production: no test, no way back |
| Fix soon | Ten questions, no limits, no attack test |
| Fix soon | No owner, and nobody asked the data protection officer |
| Note | It is not free. Website visitors have no Microsoft 365 Copilot licence, so credits are charged |

**Score:** not passed. For example: fit to the problem 2, tools and credentials 0, identity 0, quality evidence 1, security 0, cost 0.

</details>

**Verify:** you have at most three stop points, and each one names a step that the team can start today.

### Task 4: A mock interview

**Cost:** `free-tier` · **Time:** 45 min

1. Choose a scenario from this [list without answers](../../docs/capstone.md#4-mock-interview-scenarios). Do not open its last column yet.
2. Talk for 15 minutes, with a drawing. Record yourself or ask a friend.
3. Say your assumptions first. Name one alternative and why you did not take it.
4. Now open the model outline in the last column. Write down two things that you missed.

**Verify:** you asked at least four questions before the first product name.

### Task 5: One page for a director

**Cost:** `free-tier` · **Time:** 60 min

Write one page about Fernhollow Help for Clara Jensen, the Finance Director of Fernhollow. Clara has five minutes and does not know what a harness is.

1. The problem, with a number.
2. What we propose, in two sentences.
3. What it costs for a year, as a range, and what could make it more expensive. One pack of 25,000 credits costs 200 USD a month ([cost model](../../docs/architecture/cost-model.md#3-monthly-estimate)).
4. The biggest risk, and what we do about it.
5. What you need from Finance, and by when.

**Verify:** give it to a person outside IT. After one read they can say what it costs and what you want from them.

## 5. Principal extension

> **Status: a work list, not a full module.** The tasks are real, but there are no worked examples yet. Module 15 covers the ground for one company. This part goes wider: a programme with many teams.

| # | Work | Result | Starts from |
| --- | --- | --- | --- |
| P1 | **Portfolio.** States of an agent: proposed, building, live, ending, closed. What must be true to enter and to leave each one? | A register and an agenda for a monthly review | Module 15, tasks 1 and 6 |
| P2 | **Environments at scale** for six business areas. Who pays for storage and licences? | One diagram, one policy table | Module 15, section 2 |
| P3 | **Credit strategy** for 12 months: packs, pay-as-you-go, limits, alarms | A forecast with a low, expected and high case | Task 1, [cost model](../../docs/architecture/cost-model.md) |
| P4 | **Operating model.** Who decides, who builds, who is called at night? | A table with one responsible role for each decision | Module 15, task 6 |
| P5 | **Build or buy** for 15 use cases | A decision tree that other architects can use without you | Task 2, [ADR 0002](../../docs/architecture/adr/0002-copilot-studio-vs-declarative-vs-pro-code.md) |
| P6 | **Strategy paper** for the board | At most three pages and one summary page | Task 5, [capstone](../../docs/capstone.md) criteria 10 and 11 |

Each claim about licences, prices or previews needs a link to an official page and its date.

## 6. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Start with the product | You solve the wrong problem well | The five questions |
| One exact cost number | It is wrong, and people remember it | A range, and the assumption behind it |
| An ADR without a disadvantage | Nobody trusts the other ones | Write the price you pay |
| A review with 30 comments | The team fixes the easy ones | Three stop points first |
| Technical words for a director | A polite nod, no decision | What it costs, what can go wrong, what you need |

## 7. Interview questions

1. *A director wants an agent. What do you ask first?* What takes too long today, for whom, and how do we notice that it got better?
2. *When would you say no?* When a rule or a form does it, when nobody will own it, or when a wrong answer is dangerous and no person checks.
3. *How sure are you about this cost?* It is a range. Active users matter most, so I measure them in a pilot with 50 people before we buy for a year.
4. *Tell me about a decision that you would take differently today.* Have a true example ready: the situation, what you did not know, and what you check now.

## 8. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-100 | Plan AI-powered business solutions; evaluate costs and benefits; design AI strategy |

## 9. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Credit rates](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) (2026-12-04)
- [Harnesses](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview) (2026-11-27)
- [Copilot Studio guidance](https://learn.microsoft.com/en-us/microsoft-copilot-studio/guidance/)
