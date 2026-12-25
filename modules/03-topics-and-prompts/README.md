# 03. Topics, variables and prompt engineering

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `trial` | 3 h | AB-620 | 2 |

**What you will be able to do:**

- build a topic that collects information step by step, with variables and conditions;
- use Power Fx for small calculations and checks in a topic;
- write a prompt (the prompt tool) that turns free text into clean, structured output;
- decide what belongs in a topic, in instructions or in a prompt.

**Before you start:** [module 01](../01-first-agent/README.md). Fernhollow Help is imported and its knowledge is uploaded.

## 1. The idea in plain words

**Why topics:**

- Some conversations must always go the same way. To raise an IT request, Fernhollow needs:
  - a category;
  - a short description;
  - how urgent it is;
  - the asset tag, if a device is involved.
- If you leave that to the model, it will sometimes forget a field. A **topic** is a small, fixed conversation path that asks the questions in order and keeps the answers in **variables**.

**Why prompts:**

- Users write messy text: "tablet dead again since tuesday, FHW 104233, need it for the Coast site tomorrow". A **prompt** is a reusable instruction to a model, with inputs and outputs.
- It can turn that text into tidy fields: category, asset tag, urgency and a one-line summary.
- Topics then use those fields.

**What prompt engineering means here:** writing that instruction so it gives the same, checkable output every time.

## 2. Architect depth

### Where each piece of logic belongs

| Logic | Best place | Why |
| --- | --- | --- |
| Behaviour on every turn (scope, tone, refusals) | Agent instructions | Applies everywhere |
| A process with required fields and order | Topic | Deterministic, testable, cheap (classic answers cost 1 credit) |
| Turning free text into structured data, classifying, summarising | Prompt tool | Reusable, versioned, testable on its own |
| Rules that must never be wrong (limits, approvals) | Power Fx in a topic, or a flow, reading an environment variable | The model must not decide these |
| Facts | Knowledge | Updated without changing the agent |

### Topics with generative orchestration

**Choosing a topic:**

- The planner picks a topic by its **description**, not only by trigger phrases.
- Write the description as "Use this topic when ...". Say when **not** to use it.

**Filling inputs:**

- Topic **inputs** can be filled by the planner from what the user already said. "My tablet FHW-104233 is broken" can fill the asset tag without asking again.
- Give each input a clear description.

**Returning outputs:** topic **outputs** let the planner use the result in its answer.

**Ending a topic:** "End all topics" cancels the current plan. Use it after a final answer, so the planner does not add more.

### Variables

| Scope | Lives for | Example |
| --- | --- | --- |
| Topic | One topic run | `Topic.Category` |
| Global | The whole conversation | `Global.UserRegion` |
| System | Set by Copilot Studio | `System.User.DisplayName`, `System.Conversation.Id` |
| Environment variable | Per environment, from the solution | `fhw_ApprovalLimitEur` |

### Prompt engineering for prompts that run in production

- **Structure:** give the role, the task, the input, the exact output format and examples. Ask for JSON output when a topic will read it.
- **"I don't know":**
  - Say what to do when information is missing, for example `"asset_tag": null`.
  - Never let the model guess an ID.
- **Model:** keep the prompt model on the default unless you measure a gain. Different models cost different credits (basic, standard and premium AI tools).
- **Testing:** test prompts with a small set of inputs, including bad ones, and keep them in the repo.

### Content moderation

Moderation can be set at three levels:

- per agent;
- per generative answers node;
- per prompt.

The node or prompt setting wins over the agent setting. Keep High unless a measured false-positive problem forces a change, and record that decision in an ADR.

## 3. How it fits

```mermaid
flowchart TB
  u([I need help, my tablet FHW 104233 is dead]) --> planner{Planner}
  planner -- description match --> topic[Topic: Raise a request]
  topic --> prompt[Prompt: extract request fields]
  prompt --> vars[(Topic variables<br/>category, asset tag, urgency, summary)]
  vars --> ask{Anything missing?}
  ask -- yes --> q[Ask only for missing fields]
  ask -- no --> confirm[Confirm with the user]
  q --> confirm
  confirm --> later[Module 04: a flow creates the request]
```

## 4. Tasks

### Task 1: Read a topic as code

**Cost:** `trial` · **Time:** 15 min

1. Open the Greeting topic in Copilot Studio. Then open its code view (the "..." menu, **Open code editor**).
2. Compare it with `src/solutions/FernhollowAgents/botcomponents/fhw_fernhollowHelp.topic.Greeting/data`.
3. Find the trigger, the message node and the end of the topic.

**Verify:** you can explain what `OnRecognizedIntent`, `SendActivity` and `CancelAllDialogs` do.

### Task 2: Build the "Raise a request" topic

**Cost:** `trial` · **Time:** 45 min

1. Inside the **FernhollowAgents** solution, add a topic to Fernhollow Help named **Raise a request**.
2. Give it this description: "Use this topic when the user wants IT, HR or Procurement to do something for them, for example fix a device, give access, or buy an item. Do not use it for questions about policies."
3. Add these **inputs**, each with a description:
   - `Category`: a choice of IT, HR, Procurement;
   - `Description`: text;
   - `Urgency`: a choice of Low, Normal, Urgent;
   - `AssetTag`: text, optional.

   Module 04 adds the amount, and module 05 adds the vendor and the requester.
4. Ask only for inputs that are still empty.
5. For IT requests about a device, ask for the asset tag if it is missing.
6. End with a summary message that repeats all fields, and ask the user to confirm.

**Verify:**

- "My tablet FHW-104233 does not charge, I need it today" fills Category, AssetTag and Urgency without asking.
- The topic asks only for what is missing.

### Task 3: Validate with Power Fx

**Cost:** `trial` · **Time:** 20 min

1. After the asset tag is collected, add a condition that checks the format with Power Fx, for example `IsMatch(Topic.AssetTag, "FHW-\d{6}")`.
2. If it does not match, explain the format and ask again, at most twice.

**Verify:**

- "FHW-12" is rejected with a helpful message.
- "FHW-104233" is accepted.

### Task 4: Write a prompt that extracts the fields

**Cost:** `trial` · **Time:** 40 min

1. Create a **prompt** (Tools, Add a tool, Prompt) named "Extract request fields".
2. Input: the user's text. Output: JSON with these fields:
   - `category`;
   - `asset_tag` (null if missing);
   - `urgency`;
   - `summary` (at most 12 words).
3. In the prompt, give the rules and two examples. Include one example with no asset tag.
4. Test it with these 6 inputs. Save them, with the outputs, in your results file:
   1. "tablet dead again since tuesday, FHW 104233, need it for the Coast site tomorrow"
   2. "please give me access to the finance system"
   3. "we need 4 new torque wrenches for the North site"
   4. "how many leave days do I have" (not a request)
   5. "URGENT phone stolen from van"
   6. "asset 99" (bad tag)

**Verify:**

- All six outputs are valid JSON.
- `asset_tag` is `FHW-104233` for input 1, and `null` for inputs 2, 3 and 6.
- Input 4 is marked as not a request: decide how, and say so in the prompt.

### Task 5: Use the prompt in the topic

**Cost:** `trial` · **Time:** 20 min

1. In **Raise a request**, call the prompt at the start with the user's message.
2. Fill the topic variables from its output.
3. Keep the questions for anything still missing.

**Verify:** for input 1 from Task 4, the topic asks no questions and goes straight to the confirmation.

### Task 6: Export and read your diff

**Cost:** `trial` · **Time:** 15 min

Export and unpack the solution ([CONTRIBUTING.md, step 5](../../CONTRIBUTING.md#5-export-your-work-as-readable-source)). Find your new topic folder and the prompt component in `git diff`.

**Verify:**

- The topic YAML shows your inputs, conditions and Power Fx.
- No environment URL or ID appears in the diff (`python scripts/check_repo.py env-urls`).

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Topic description says only "Raise a request" | The planner also uses it for policy questions | "Use when... Do not use for..." |
| Asking every question even when the user already said it | Annoying, and users drop off | Topic inputs with descriptions, and ask only when empty |
| Letting the model decide approval limits | Wrong or manipulable decisions | Read `fhw_ApprovalLimitEur` and compare with Power Fx or in a flow |
| Prompt output in free text | The topic cannot read it reliably | Ask for JSON with a fixed schema and examples |
| Testing a prompt with one input | It breaks on real, messy text | Keep a small input set, including bad inputs |

## 6. Interview questions

1. *When do you use a topic instead of letting generative orchestration handle it?* When the steps, fields or wording must be the same every time, or when a rule must never be wrong. Topics are also cheaper per answer.
2. *How do topics and generative orchestration work together?* The planner picks the topic by its description, fills its inputs from the conversation, and uses its outputs. The topic owns the fixed part.
3. *How do you make a prompt reliable enough for production?* A clear role and task, an exact output schema, examples including edge cases, explicit "null when missing" rules, a saved test set, and moderation settings recorded.
4. *A rule like "purchases over 500 EUR need Procurement approval" changes every year. Where do you put it?* In an environment variable, compared in a topic or flow. It does not belong in instructions or a prompt.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-620 | Plan and configure agent solutions: instructions, workflows, model selection. (Note: the updated exam removes "Configure topics" as a separate skill; topics still matter in real projects.) |
| AB-410 | Build business application logic (Power Fx) |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Generative orchestration (topic inputs, outputs and triggers)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions) (2026-11-09)
- [Prompt model settings](https://learn.microsoft.com/en-us/microsoft-copilot-studio/prompt-model-settings) (2026-09-14)
- [Add tools to an agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent) (2026-11-16)
- [Copilot Credits rates](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) (2026-11-24)
