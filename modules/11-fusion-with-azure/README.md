# 11. Fusion with Azure: search, models and pro-code agents

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `free-tier` `needs-licence` `payg` | 4 h | AB-100 | 9 |

**What you will build:** you measure how a search service finds the right policy, connect your own Azure search index to an agent, and (optional) use your own model in a prompt.

**You know it worked when:** you can show a number for "the right policy was found", and an agent answers from the index with a link to the source.

**What you will be able to do:**

- say which work belongs in Copilot Studio and which in Azure;
- explain chunking, keyword search and vector search with an example;
- connect Azure AI Search as knowledge, and know its limits;
- write the contract between a low-code team and a pro-code team.

**Before you start:** Python 3.12 or newer for tasks 1 and 2. For task 3: `azd up` from [module 00](../00-setup/README.md) and module 02.

**Short on time?** Do tasks 1 and 2 (45 minutes). They are free and need no account.

> **Name change:** Microsoft renamed **Azure AI Search** to **Foundry IQ** in November 2026. The portal may show "Foundry IQ (Azure AI Search)". The service, addresses, tools and prices are the same ([source](https://learn.microsoft.com/en-us/azure/search/whats-new)). Copilot Studio still says Azure AI Search, so this page does too.
>
> **New here?** Fernhollow Wind Services is the made-up company of this course. **Fernhollow Help** is its agent for IT, HR and purchasing questions. Unknown word? Look in the [glossary](../../docs/glossary.md).

## 1. The idea in plain words

A restaurant can buy bread or bake it. Most buy it, and bake only what makes them special.

Copilot Studio is the ready kitchen: chat, channels, sign-in, approvals. Azure is where you bake your own: your own search, your own model, your own code. **Fusion** means that both teams work on one meal. The low-code team owns the conversation. The pro-code team owns a few difficult parts behind it.

There are three doors between the two:

| Door | You bring | Example |
| --- | --- | --- |
| **Knowledge** | A search index | 4,000 maintenance manuals, cut and ranked your way |
| **Prompt** | A model | A model that your team tested for one narrow task |
| **Tool** | An API or an MCP server | The asset API (module 04), the vendor server (module 07) |

**Use a door only when you can name what the built-in part does not do.**

## 2. Architect depth

> Read "How search finds a passage" before task 1, and the three doors before task 2. The rest can wait.

### How search finds a passage

1. **Chunking.** Long files are cut into pieces. Our kit cuts at each heading: 37 pieces from 7 files.
2. **Ranking.** The question is compared with each piece.
3. **Grounding.** The best pieces go to the model, which writes the answer.

If step 2 misses the right piece, no model can save the answer. So measure step 2 alone, before you judge answers.

| Way to rank | Finds | Misses |
| --- | --- | --- |
| **Keyword** | Exact words, codes such as `FHW-104233` | Other words for the same thing ("holiday" for "leave") |
| **Vector** | Similar meaning | Exact codes and rare names |
| **Hybrid** | Both | Costs more, needs a model for the vectors |

### Door 1: Azure AI Search as knowledge

From the [official page](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-azure-ai-search) (2026-12-17):

- One index for each connection. It works on the **standard harness**: the engine of agents that you make in the classic experience.
- The page describes a **vector index with integrated vectorisation**. Our index has keywords only, because that is free. Whether Copilot Studio accepts it is **not confirmed** ([verification](../../docs/verification.md) item 57).
- A link appears in the answer only when the index has a field with a full web address. Ours is called `url`.
- With the **Access Key** option, the page asks for the **admin key**. That key can delete the index. For production choose a Microsoft Entra ID option with read rights only.
- Everybody sees everything in the index. If people may not read the same documents, the built-in SharePoint knowledge is safer, because it follows each user's rights.

### Door 2: your own model in a prompt

From the [official page](https://learn.microsoft.com/en-us/microsoft-copilot-studio/bring-your-own-model-prompts) (2026-12-21):

- It works for **prompts**, not for the agent's planner.
- The model must offer the **chat completions** address, ending in `/chat/completions`.
- **GPT-5 models and later are not supported here.** The model that this kit deploys (`gpt-5.4-mini`) cannot be used through this door. To use it, call it from your own API (door 3).
- Azure bills the model tokens separately.
- In a data policy the connector is called **Azure AI Foundry**.

### Door 3: an API that you own

This is the most open door, and the one with the most duties. Write a contract before any code:

| Point | Question | Example answer |
| --- | --- | --- |
| Owner | Who is called at 02:00? | Data team, on-call list |
| Input and output | Which fields, which format? | OpenAPI file in Git |
| Sources | How does the answer prove itself? | Every answer has title and link |
| "I do not know" | How does the API say it found nothing? | An empty list, not a guess |
| Time | How long may it take? | 95 of 100 answers within 8 seconds |
| Identity | Does it know the user? | Yes, token (module 09) |
| Change | How are breaking changes announced? | New version next to the old one, 60 days |

A tool or flow that runs longer than about 100 seconds can fail in the chat (module 04). Plan long work as "I started it, you will get a message".

### When not to use Azure

- The policies fit into 10 files, and everyone may read them. Uploaded files are enough.
- Nobody will own the Azure part next year.
- The only reason is "we may need more control later".

[ADR 0003](../../docs/architecture/adr/0003-knowledge-source-choice.md) records this order for Fernhollow: files first, then SharePoint, then Azure.

## 3. How it fits

```mermaid
flowchart LR
  user([Employee]) --> agent[Fernhollow Help<br/>low-code team]
  agent -- "door 1: knowledge" --> idx[(Search index<br/>37 sections)]
  agent -- "door 2: prompt" --> model[Own model<br/>chat completions]
  agent -- "door 3: tool" --> api[Own API or MCP server]
  files[Policy files in Git] -- index_knowledge.py --> idx
  api --> idx2[(Large index,<br/>own ranking)]
  subgraph azure[Azure, pro-code team]
    idx
    model
    api
    idx2
  end
```

## 4. Tasks

### Task 1: Measure search on your own computer

**Cost:** `free-tier` · **Time:** 30 min

The lab ranks the same 37 sections with the same method (BM25) that keyword search in Azure is based on.

1. Ask a clear question:

   ```powershell
   python scripts/search_lab.py ask "Who approves an order of 20000 EUR?"
   ```

2. Ask as a user would. The leave policy says "annual leave", not "holiday":

   ```powershell
   python scripts/search_lab.py ask "Can I take my holiday later?"
   ```

3. Score the 29 policy questions of the evaluation set:

   ```powershell
   python scripts/search_lab.py score
   ```

4. The same, but the model gets only one result:

   ```powershell
   python scripts/search_lab.py score --top 1
   ```

5. The same, with whole files and no chunking:

   ```powershell
   python scripts/search_lab.py score --chunk file
   ```

**Verify:** you have these numbers and can explain them.

| Setting | Right policy found | Words sent to the model |
| --- | --- | --- |
| Sections, top 3 | 29 of 29 | about 220 |
| Sections, top 1 | 24 of 29 | about 80 |
| Whole files, top 3 | 28 of 29 | about 1,042 |

- In step 2 the leave policy is not in the list. It is only fourth (add `--top 5` to see it), so the model never gets it. The word "later" matches the purchasing policy instead. That is the weakness of keyword search.
- 29 of 29 looks perfect, but the people who wrote these questions had read the policies. Real users say "holiday".

### Task 2: Choose the door

**Cost:** `free-tier` · **Time:** 15 min

For each request choose: built-in, door 1, door 2, door 3, or not possible today. Write one reason.

| Request | Your choice |
| --- | --- |
| "Search 4,000 manuals. Technicians type error codes" | |
| "Answer from the 7 policy files" | |
| "Sort incoming requests with a model that our data team trained" | |
| "Tell me the next free crane from the planning system" | |
| "Use the newest model in the agent's planner through our own subscription" | |

<details markdown="1">
<summary>One possible answer (open it after you wrote yours)</summary>

| Request | Choice | Reason |
| --- | --- | --- |
| 4,000 manuals, error codes | Door 1 | Many files, and codes need keyword search |
| 7 policy files | Built-in | Small, and everybody may read them |
| Sort requests with our model | Door 2, or door 3 | Door 2 if the model offers chat completions, otherwise your own API |
| Next free crane | Door 3 | Live data from another system |
| Newest model in the planner | Not possible today | Your own model works in prompts, not in the planner |

</details>

**Verify:** your reasons name what the built-in part does not do.

### Task 3: Connect your index to an agent

**Cost:** `free-tier` `needs-licence` · **Time:** 50 min

Use a **test agent**, not Fernhollow Help. Microsoft warns that a badly made connection can stop the Azure AI Search window from opening, for all agents in the environment. So follow the steps in this order.

1. Update the index. It now has the `url` field for citations:

   ```powershell
   azd hooks run postprovision
   ```

2. Look at the endpoint and the index name:

   ```powershell
   azd env get-values
   ```

3. In the Azure portal open your search service, **Settings**, **Keys**. Copy the **primary admin key** into your password manager.
4. Open the **classic experience** ([how](../01-first-agent/README.md#task-2-build-your-own-small-agent)). Create an agent `Search test`. In **Settings**, **Generative AI**, turn off **Allow ungrounded responses**.
5. Open **Add knowledge**, **Featured**, **Azure AI Search**. Under **Your connections** choose **Create new connection**.
6. Choose **Access Key**. Enter the endpoint (`AZURE_SEARCH_ENDPOINT`) and the key. Select **Create** and wait for the green check mark. Select **Next**.
7. Enter the index name `fernhollow-policies`. Select **Add to agent**. Wait for **Ready**.
8. Ask: "Who approves an order of 20000 EUR?" and "Can I take my holiday later?".

**Verify:**

- The first answer names the Regional Director and links to the purchasing policy.
- For the second one, compare with task 1. The planner may change the words of a question before it searches. Write down what happened.
- If the index is refused because it has no vectors, keep the error text and open an issue. That closes verification item 57.

### Task 4 (optional): Your own model in a prompt

**Cost:** `payg` `needs-licence` · **Time:** 45 min

This costs a small amount in Azure. Set a budget first ([module 00](../00-setup/README.md)).

1. In Microsoft Foundry deploy a chat model that is **older than GPT-5** or from another family, and that is not about to retire. Check the retirement date on its page first.
2. In the same test agent open **Tools**, **New tool**, **Prompt**. Write a prompt that sorts a request into Urgent, Normal or Low with the rules of the [service requests guide](../../src/knowledge/company-service-requests-guide.md).
3. In the **Model** field select **+**. Enter the deployment name and the base model name exactly as Foundry shows them, and the address that ends in `/chat/completions`.
4. Test the prompt with ten requests from [requests.csv](../../src/data/requests.csv). Then test the same prompt with a built-in model.
5. Compare the number of right answers, the time and the cost.

**Verify:** you have a table with two rows, and one sentence that says whether the own model is worth its extra owner.

### Task 5: Write the contract

**Cost:** `free-tier` · **Time:** 30 min

The sibling repo [azure-ai-architect-kit](https://github.com/shashikantdev3/azure-ai-architect-kit) has a pro-code API that answers from documents. `POST /api/chat` takes `{"question": "..."}` and returns `answer`, `citations`, `model` and `latency_ms`. It has **no sign-in**, so it must not be put on the internet as it is.

1. Fill in the contract table of section 2 for this API, in `docs/design/rag-contract-<your-handle>.md` (make the folder if it is missing).
2. List what must change before Copilot Studio may call it.
3. Say what the agent does with the answer. Does it repeat it word by word, or may its own model change it?

**Verify:** a developer who has never seen Copilot Studio could build the missing parts from your page.

### Task 6: Clean up

**Cost:** `free-tier` · **Time:** 10 min

1. Delete the test agents and the search connection.
2. If you made a model deployment, delete it.
3. If you do not need the Azure part this week, remove it. This deletes **all** Azure parts of the kit without asking again, also the asset API of module 04. `azd up` makes them again:

   ```powershell
   azd down --force --purge
   ```

**Verify:** the resource group is gone or shows only what you want to keep.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Judging only the final answers | You change the prompt when search is the problem | Measure search alone first (task 1) |
| Whole files as one piece | More words, more cost, worse answers | Cut at headings |
| The admin key in a production connection | One leak can delete or change the index | Entra ID with read rights |
| No web address in the index | Answers without a source link | Add a field with the full address |
| Own model without an owner | It retires, and the prompt stops | A name, a budget and a retirement date |

## 6. Interview questions

1. *Low-code or pro-code?* Both. Low-code for conversation, channels and approvals. Pro-code for special search, special models and heavy systems. The border is a contract with an owner.
2. *The agent gives wrong answers. Where do you look first?* I check whether search found the right passage. If not, I fix chunking, words or ranking. If yes, I look at the instructions and the model.
3. *Keyword or vector search?* Keyword for codes and exact terms, vector for meaning, hybrid when users do both. I decide with a test set, not by opinion.
4. *A team wants its own model "to be independent". What do you ask?* Which task does the built-in model fail, by which number? Who tests the next version? What happens on the day it retires?
5. *What is the security difference between SharePoint knowledge and an Azure index?* SharePoint answers follow the user's own rights. A shared index shows the same content to everyone, unless you build the filter.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-100 | Design integration with Azure AI services; choose a grounding strategy; low-code and pro-code together |
| AB-620 | Add enterprise knowledge sources; use Foundry models in prompts |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Azure AI Search as knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-azure-ai-search) (2026-12-17)
- [Your own model in prompts](https://learn.microsoft.com/en-us/microsoft-copilot-studio/bring-your-own-model-prompts) (2026-12-21)
- [What's new in Azure AI Search, with the name change](https://learn.microsoft.com/en-us/azure/search/whats-new) (2026-12-18)
