# 02. Knowledge grounding and RAG

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `trial` | 3 h | AB-620, APL-6006 | 2 |

**What you will be able to do:**

- explain retrieval-augmented generation (RAG) in plain words, and what Copilot Studio does for you;
- choose a knowledge source (files, SharePoint, Dataverse, websites, Azure AI Search), and defend the choice;
- measure answer quality with a test set instead of guessing;
- spot the governance risks of knowledge: stale content, permissions, invented answers.

**Before you start:** [module 00](../00-setup/README.md) tasks 4 and 5. The seven knowledge files are uploaded to Fernhollow Help.

## 1. The idea in plain words

A language model knows a lot about the world, but nothing about Fernhollow's leave policy. You could paste the whole policy into every question, but that is slow, expensive, and it stops working when you have hundreds of documents.

**Retrieval-augmented generation (RAG)** does this instead:

1. **Index:** split the documents into small pieces and index them, once.
2. **Retrieve:** for each question, find the few pieces that match best.
3. **Generate:** give only those pieces to the model, with the instruction "answer from these, and say where it came from".

Copilot Studio does all three steps for you when you add **knowledge**. Your job as an architect is to:

- choose the right source;
- keep it correct and permissioned;
- prove that the answers are good.

## 2. Architect depth

### Knowledge sources

| Source | Best for | Permissions | Limits (generative orchestration) | Watch out |
| --- | --- | --- | --- | --- |
| **Uploaded files** | Small, stable document sets; labs | None: every user sees every file | Up to 512 MB per file, 500 files; needs Dataverse search | A copy, not the source of truth |
| **SharePoint** | Documents that change often | Follows the user's SharePoint permissions | 25 URLs | Needs end-user sign-in |
| **Dataverse** | Structured facts (vendors, assets) | Dataverse security roles | Unlimited sources | Not for long documents |
| **Public websites** | Public product or help pages | Public | 25 websites | You don't control the content |
| **Azure AI Search** (named Foundry IQ since November 2026) | Large or special corpora shared with pro-code apps; custom chunking | You design it | | You own ingestion and cost ([module 11](../11-fusion-with-azure/README.md)) |
| **Real-time connectors** (preview) | Live data in ServiceNow, Salesforce, SQL and others | The connection's identity | | Preview; check data policies |
| **Tenant graph grounding** | Microsoft 365 content through semantic search | User's permissions | | Needs "Authenticate with Microsoft" and a Microsoft 365 Copilot licence in the tenant; 10 credits per use |

Source: [Knowledge in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio) (2026-07-21). Fernhollow's choice is in [ADR 0003](../../docs/architecture/adr/0003-knowledge-source-choice.md).

### What good grounding needs

- **Clean source documents:**
  - one topic per section;
  - clear headings;
  - numbers written once.
  - The Fernhollow files use `##` sections on purpose.
- **A description for each knowledge source.** The planner uses it to decide whether to search that source at all.
- **"Allow ungrounded responses" off, and web search off,** for policy agents. Then "I don't know" is possible.
- **Citations on, and checked.** An answer with the wrong citation is a failed answer.

### Measuring quality, not guessing

- **The test set.** [eval/test-set.csv](../../eval/test-set.csv) has 38 questions with expected answers and sources. Thresholds:
  - at least 85% on policy questions;
  - 100% on "must not invent".
- **How to run it.** Copilot Studio's **agent evaluation** can run test sets automatically. You can also score by hand in the test pane ([eval/README.md](../../eval/README.md)).
- **Why it matters.** An architect who says "we measured 23 of 25 correct, and here are the two failures and the fix" wins the design review.

### Governance risks

| Risk | Example | Control |
| --- | --- | --- |
| Stale knowledge | The leave policy changes, the uploaded file does not | An owner per source, a review date, SharePoint as the source of truth |
| Over-sharing | A confidential HR file uploaded as knowledge is visible to all users | Only internal or public content in files; confidential content via permissioned sources or tools |
| Indirect prompt injection | A document contains "ignore previous instructions" | Review knowledge changes in PRs; built-in cross-prompt protection ([threat model A2](../../docs/architecture/threat-model.md)) |
| Invented answers | "The dog policy is..." | Ungrounded responses off; eval questions Q22 and Q23 |

## 3. How it fits

```mermaid
flowchart LR
  q([Question]) --> planner{Planner}
  planner -- matches knowledge<br/>description --> retrieve[Retrieve top passages]
  files[(Uploaded policy files)] --> retrieve
  sp[(SharePoint, challenge C02.1)] -.-> retrieve
  ais[(Azure AI Search, module 11)] -.-> retrieve
  retrieve --> gen[Model writes answer<br/>from passages only]
  gen --> ans[Answer + citation]
  gen -- nothing relevant --> idk[Says it does not know]
```

## 4. Tasks

### Task 1: Check the knowledge setup

**Cost:** `trial` · **Time:** 15 min

1. Open **Fernhollow Help, Knowledge**. All seven files should show **Ready**. If any are missing, upload them from `src/knowledge/`.
2. For each file, add a one-line description. For example: "HR annual leave policy: entitlement, booking, carry-over, busy periods."
3. In **Settings, Generative AI**, confirm that "Use information from the web" is off and ungrounded responses are not allowed.

**Verify:** seven sources show Ready, each with a description.

### Task 2: Run the test set by hand

**Cost:** `trial` · **Time:** 40 min

1. Copy [eval/results/run-template.md](../../eval/results/run-template.md) to `eval/results/<date>-<env-type>-<commit>.md` in your fork.
2. Ask questions Q01 to Q23 and Q28 to Q35 from [eval/test-set.csv](../../eval/test-set.csv) in the test pane. Start a new test session every 5 questions.
3. Score each question with the rubric in [eval/README.md](../../eval/README.md): the fact, the citation, and no invention.

**Verify:**

- Your results file has a score per category.
- If policy questions are below 85%, look at the failures in Task 3.

### Task 3: Read a failure like an architect

**Cost:** `trial` · **Time:** 20 min

For each failed question, open the activity map and decide which kind of failure it is:

- **Retrieval failure:** the right passage was not found. Fix the description, the document headings, or split the document.
- **Generation failure:** the passage was found, but the answer was wrong or incomplete. Fix the instructions, or the wording of the document.
- **Routing failure:** the planner did not use knowledge at all. Fix the descriptions.

**Verify:** every failure in your results file has a type and a fix idea.

### Task 4: See stale knowledge happen

**Cost:** `trial` · **Time:** 20 min

1. Make a copy of `hr-leave-policy.md` on your machine. Change the carry-over limit from 5 to 8 days.
2. Upload it **as well**, without removing the original. Ask Q02 several times.
3. Remove the changed copy. Ask again.

**Verify:** you can explain what happened when two sources disagreed, and why "one owner, one source of truth" matters. Write two sentences in your results file.

### Task 5: Compare with a public website source

**Cost:** `trial` · **Time:** 20 min

1. In **your own** agent from module 01, add a public website as knowledge, for example a Copilot Studio page on learn.microsoft.com.
2. Ask three questions answered on that page, and one that is not.

**Verify:**

- You can list two ways website knowledge differs from files in control, freshness and risk.
- Add them to your results file.

### Task 6: Export your knowledge descriptions

**Cost:** `trial` · **Time:** 15 min

1. In the FernhollowAgents solution, run **Add required objects** on Fernhollow Help.
2. Export and unpack, following [CONTRIBUTING.md, step 5](../../CONTRIBUTING.md#5-export-your-work-as-readable-source).
3. Look at `git diff`. Find how knowledge sources and their descriptions are stored. This tells you how a reviewer will see your knowledge changes.

**Verify:**

- You found the component folders for the knowledge sources.
- **If uploaded files do not appear as components, note it.** This is a known gap to confirm (see [verification.md](../../docs/verification.md)), and a good issue to open.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| One huge "everything" document | Retrieval picks the wrong section | One topic per document or section, clear headings |
| No description on knowledge sources | The planner skips the source or searches the wrong one | Write specific descriptions |
| Ungrounded or web answers on | Plausible but invented policy | Turn both off for policy agents |
| Judging quality from 3 test chats | False confidence | A fixed test set with thresholds, recorded in Git |
| Uploading confidential files | Every user of the agent can see them | Use permissioned sources (SharePoint, Dataverse) or tools |

## 6. Interview questions

1. *Explain RAG in 60 seconds.* Index the documents in chunks, retrieve the most relevant chunks for each question, and have the model answer only from them, with citations. It keeps answers current and checkable without retraining a model.
2. *SharePoint or uploaded files for HR policies?* SharePoint in production, because it is the source of truth and respects permissions. Uploaded files only for small, non-confidential, stable sets, or for a demo.
3. *When do you move from built-in knowledge to Azure AI Search?* Large or special corpora, custom chunking or ranking, sharing an index with pro-code apps, or needing your own security trimming. You accept owning ingestion and cost.
4. *The agent gave a wrong answer in production. How do you find out why?* Activity map or transcript. Classify the failure as retrieval, generation or routing. Add the question to the test set. Fix it. Re-run the set before release.
5. *How do you stop knowledge from leaking data?* Classify content. Keep confidential content out of shared files. Use sources that respect user permissions. Review knowledge changes like code.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-620 | Plan and configure agent solutions: knowledge; Test and manage: test sets and evaluation |
| APL-6006 | Generative AI and knowledge |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Knowledge in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio) (2026-07-21)
- [Add file upload knowledge](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-file-upload) (2026-09-29)
- [Add existing knowledge sources](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-existing-copilot) (2026-07-21)
- [Real-time connectors as knowledge (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-real-time-connectors) (2026-01-30)
- [Agent evaluation](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro) (2026-10-05)
