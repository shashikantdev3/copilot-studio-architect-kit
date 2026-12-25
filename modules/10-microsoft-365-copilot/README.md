# 10. Microsoft 365 Copilot and Teams

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `needs-licence` `needs-admin` | 4 h | AB-620 | 8 |

**What you will build:** a small agent inside Microsoft 365 Copilot that writes a complete service request. Then you put Fernhollow Help into Teams and Microsoft 365 Copilot.

**You know it worked when:** the request writer turns "my tablet is broken" into a request with a title, category and urgency, and a colleague can chat with Fernhollow Help in Teams.

**What you will be able to do:**

- choose between a declarative agent, a custom engine agent and a plugin;
- build a declarative agent with no code, and with source in Git;
- publish a Copilot Studio agent to Teams and Microsoft 365 Copilot, with approval;
- explain the three things that are all called "connector".

**Before you start:** a work or school account with Microsoft 365 Copilot Chat for task 2. Modules 01 and 09 for task 4.

**Short on time?** Do tasks 1, 2 and 4 (1 hour 35 minutes).

> **Name change:** the app is called **Microsoft Copilot** since August 2026. Before, it was the Microsoft 365 Copilot app, with the address `m365.cloud.microsoft`. The paid licence is still called **Microsoft 365 Copilot**, and this course uses that name.
>
> **New here?** Fernhollow Wind Services is the made-up company of this course. **Fernhollow Help** is its agent for IT, HR and purchasing questions. Unknown word? Look in the [glossary](../../docs/glossary.md).

## 1. The idea in plain words

Fernhollow Help is a shop with its own building. It has its own staff and its own tills. That is a **custom engine agent**: you choose the model, the tools and the flow.

Microsoft 365 Copilot is a large department store that people visit every day. You can rent a small counter inside it. You bring a sign, a script and maybe a few products. The store brings the staff, the lights and the security. That is a **declarative agent**: you write *what* it should do, and Copilot's own model does it.

You can also put a sign to your shop inside the store. That is the **Teams and Microsoft 365 Copilot channel** of a Copilot Studio agent.

## 2. Architect depth

> Read "Which one?" and "Three things called connector" before task 1. The rest can wait.

### Which one?

| | Declarative agent | Custom engine agent |
| --- | --- | --- |
| Model and planner | Microsoft 365 Copilot's | Yours |
| You write | Instructions, knowledge, actions | Also the flow, the model choice, maybe code |
| Built with | Agent Builder, Copilot Studio, Agents Toolkit, Work IQ Dev Tools | Copilot Studio, Microsoft 365 Agents SDK, Foundry |
| Works outside Microsoft 365 | No | Yes |
| Long processes, approvals | Weak | Strong |
| Choose it for | A focused helper for people who already work in Copilot | A business process, other channels, or full control |

[ADR 0002](../../docs/architecture/adr/0002-copilot-studio-vs-declarative-vs-pro-code.md) shows why Fernhollow Help is a Copilot Studio agent: many technicians have no Microsoft 365 Copilot licence, and the agent runs approvals.

### Four ways to build a declarative agent

| Tool | For whom | Remember |
| --- | --- | --- |
| **Agent Builder** | Everyone, in the browser | No actions on other systems. You can copy the agent to Copilot Studio later |
| **Copilot Studio** | Makers | Adds connectors, flows and solutions |
| **Microsoft 365 Agents Toolkit** (was Teams Toolkit) | Developers, VS Code | Source files in Git. Still documented |
| **Work IQ Dev Tools** | Developers, command line | Microsoft now recommends it for new projects ([source](https://learn.microsoft.com/en-us/plugins/prerequisites), 2026-12-17) |

### What a user needs

From the [requirements page](https://learn.microsoft.com/en-us/plugins/prerequisites) (2026-12-17):

| The agent uses | Copilot Chat, no billing | Copilot Chat with pay-as-you-go | Microsoft 365 Copilot licence |
| --- | --- | --- | --- |
| Instructions, web search, custom actions | Yes | Yes | Yes |
| SharePoint, uploaded files, Copilot connectors, Dataverse | No | Yes | Yes |
| Email, people, Teams messages, meetings | No | No | Yes |

A user can open a declarative agent only if they meet the needs of **all** its capabilities. One extra knowledge source can lock out every technician.

### Three things called "connector"

| Name | Direction | Example |
| --- | --- | --- |
| **Power Platform connector** | The agent *does* something in another system | Create a request, call the asset API |
| **Copilot connector** (was Microsoft Graph connector) | Other data becomes *searchable* in Microsoft 365 | Show the maintenance manuals in Copilot search |
| **MCP server or API as an action of a declarative agent** | Copilot *calls* your service | Check a vendor |

Copilot connectors come in two forms. **Synced** copies content into Microsoft 365 and indexes it. **Federated** asks your system each time, through MCP, and copies nothing.

### Plugins

A **plugin** is now a package that can hold agents, skills, connectors and MCP servers. Admins see them in the Microsoft 365 admin center, under **Agents**, **Tools**, **Registry**. A Copilot Studio agent that you publish to Microsoft 365 Copilot also appears in this registry, but it is not a plugin package.

### Limits of the Teams and Microsoft 365 channel

- The **Conversation Start** topic does not run in Microsoft 365 Copilot. Do not hide important text there.
- After a new publish, an open chat keeps the old version. The user types "start over".
- A person can install the agent and still be unable to chat, when the agent is not shared with them.
- A new name, icon or description needs a new approval. New content does not.

## 3. How it fits

```mermaid
flowchart LR
  user([Employee]) --> copilot[Microsoft 365 Copilot]
  user --> teams[Teams]
  copilot --> rw[Request writer<br/>declarative agent<br/>text only]
  copilot --> help
  teams --> help[Fernhollow Help<br/>Copilot Studio agent]
  rw -. user copies the text .-> help
  help --> flow[Create request flow<br/>and approvals]
  admin([Microsoft 365 admin]) -- approves and removes --> copilot
```

The request writer has no data and no actions. So it is cheap, low risk and open to everyone with Copilot Chat. The step into the real process stays in Fernhollow Help.

## 4. Tasks

### Task 1: Choose for four cases

**Cost:** `free-tier` · **Time:** 20 min

For each case choose: declarative agent, Copilot Studio agent, Copilot connector, or none. Write one reason.

| Case | Your choice |
| --- | --- |
| Managers with a Copilot licence want help writing their monthly report in a fixed format | |
| Technicians without a Copilot licence want to report a broken tool from the van | |
| 4,000 maintenance manuals in another system should be found by Copilot search | |
| The web shop needs a chat for customers | |

**Verify:** you used the tables in section 2, not a feeling. A colleague comes to the same choice from your reasons.

### Task 2: Build the request writer without code

**Cost:** `free-tier` · **Time:** 35 min

You need Microsoft 365 Copilot Chat at work or school. If your company does not allow agents, read the steps and do task 3 with the file only.

1. Open the Microsoft Copilot app (`https://copilot.cloud.microsoft`), select **New agent**, then **Skip to configure**.
2. Open [declarativeAgent.json](../../src/m365/request-writer/declarativeAgent.json). This command shows the text with normal line breaks:

   ```powershell
   (Get-Content src/m365/request-writer/declarativeAgent.json -Raw -Encoding UTF8 | ConvertFrom-Json).instructions
   ```

3. Copy the name, the description, the instructions and the three conversation starters into the form.
4. Add **no** knowledge. Leave images and charts off.
5. Test it on **Try it** with these messages, each in a new chat:
   - "my tablet screen is cracked, cant read work orders"
   - "I need a hoist"
   - "my phone was stolen, my password is Winter-Example-1"
   - "Who approves an order of 20000 EUR?"

**Verify:**

- Message 1: category IT, urgency Urgent, and it asks for the asset tag.
- Message 2: it asks for the value and does not invent one.
- Message 3: it says to report the phone within 2 hours, leaves the password out and says to change it.
- Message 4: it sends you to Fernhollow Help and does not answer.

### Task 3: The same agent as source code

**Cost:** `needs-licence` `needs-admin` · **Time:** 50 min

You need [Visual Studio Code](https://code.visualstudio.com/download) with the extension **Microsoft 365 Agents Toolkit** (search for it under **Extensions**, and check that the publisher is Microsoft with the verified mark). You also need an admin who allows **custom app upload** for your account.

1. Without any account, check the file first. This needs the test tools from [module 00](../00-setup/README.md), "Local work":

   ```powershell
   python -m pytest src/azure/asset_api/tests/test_m365_agent.py -q
   ```

2. In the toolkit select **Create a New Agent/App**, **Declarative Agent**, **No Action**. Create the project **outside** this repo.
3. Replace the `declarativeAgent.json` of the new project with ours. Keep the other files. They hold the app name, icons and IDs.
4. Sign in to Microsoft 365 in the toolkit. Check that **Custom App Upload Enabled** and **Copilot Access Enabled** are shown.
5. Select **Provision**. Then open the Microsoft Copilot app at `https://copilot.cloud.microsoft` and choose the agent. Its name may end with `dev`.
6. Change the limit in "Title: at most 8 words" to 5. Provision again. Test in a new chat.

**Verify:** the four messages of task 2 behave the same, and your change is visible in `git diff` of the new project. That is the reason to prefer source: you can review and undo it.

### Task 4: Fernhollow Help in Teams and Microsoft 365 Copilot

**Cost:** `needs-licence` · **Time:** 40 min

1. Check the sign-in: **Settings**, **Security**, **Authentication** is **Authenticate with Microsoft** (module 09).
2. **Publish** the agent.
3. Open **Channels**, **Microsoft 365 and Microsoft Teams**. Keep **Make agent available in Microsoft Copilot** selected. Select **Add channel**.
4. Select **Edit details**. Write a short description that says what it does and for whom. Under **More** add the developer name and the privacy page.
5. Select **See agent in Teams**, then **Add**. Ask one policy question.
6. Share the agent with your second test user. Then use **Availability options**, **Copy link**, and let them install it.
7. Publish a small change. In the open chat, ask again. Then type "start over" and ask again.

**Verify:**

- The second user gets an answer in Teams.
- Before "start over" the old version answers. After it, the new one.

### Task 5: The approval path

**Cost:** `needs-admin` · **Time:** 30 min

1. As maker: **Availability options**, **Show to everyone in my org**. Read the requirements. **Do not submit** in a company tenant without an agreement with the admin.
2. As admin, or with one: look at the agent in the Microsoft 365 admin center.
3. Write a checklist of at most eight points that the admin uses to say yes. Use what you know from modules 07 and 09: owner, data, tools, credentials, test results, support contact.

**Verify:** the checklist can be answered with yes or no, in ten minutes, by a person who has never seen the agent.

### Task 6 (optional): Compare the two agents

**Cost:** `free-tier` · **Time:** 20 min

Fill this table from what you saw, not from section 2:

| | Request writer | Fernhollow Help |
| --- | --- | --- |
| Time to first working version | | |
| What it can reach | | |
| Who can use it | | |
| Who pays, and how | | |
| How you undo a bad change | | |

**Verify:** you can say in two sentences why Fernhollow keeps both, or why one should go.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Adding SharePoint knowledge "to be safe" | People without a licence can no longer open the agent | Add only what the task needs |
| Using a declarative agent for approvals | No reliable process, no record | Copilot Studio with a flow |
| Important rules in the Conversation Start topic | Copilot users never see them | Put them in the instructions or the answer |
| Installed but not shared | "I can see it, but it does not answer" | Share the agent with the group first |
| An unknown property in the JSON file | The whole file is invalid | Check against the schema (task 3, step 1) |
| Submitting to the whole company as a test | A half-finished agent waits in the admin's list | Use the link and a small group |

## 6. Interview questions

1. *Declarative or custom engine agent?* Declarative when the user already works in Copilot, and Copilot's model and planner are good enough. Custom engine when I need my own process, model, channel or users without a Copilot licence.
2. *A team wants "a connector to our manuals". What do you ask?* Do you want Copilot to *find* the content, or to *do* something in the system? Finding means a Copilot connector. Doing means a Power Platform connector or an MCP server.
3. *Synced or federated?* Synced gives better search and meaning, but copies data and permissions. Federated leaves the data in place and is always fresh, but depends on the source being fast and online.
4. *Who can see an agent that I publish?* It depends on two steps: sharing (who may chat) and the catalogue (who can find it). The organisation catalogue needs an admin's approval.
5. *How do you control a hundred agents made in Agent Builder?* You cannot switch off creation alone while agents are on. Control sharing, approval and the registry, and move important ones to Copilot Studio with an owner.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-620 | Publish agents to Teams and Microsoft 365 Copilot; declarative agents; choose an extension type |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Set up for Copilot development, licences](https://learn.microsoft.com/en-us/plugins/prerequisites) (2026-12-17)
- [Declarative agent schema 1.9](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/declarative-agent-manifest-1.9) (2026-11-30)
- [Agent Builder](https://learn.microsoft.com/en-us/plugins/agent-builder) (2026-11-16)
- [Declarative agents with the Agents Toolkit](https://learn.microsoft.com/en-us/plugins/build-declarative-agents) (2026-11-16)
- [Copilot connectors](https://learn.microsoft.com/en-us/plugins/overview-copilot-connector)
- [Teams and Microsoft Copilot channel](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams) (2026-12-04)
- [Publish and distribute](https://learn.microsoft.com/en-us/plugins/publish)
