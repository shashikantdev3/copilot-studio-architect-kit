# 04. Tools: connectors, agent flows, REST API and a custom connector

| Cost | Time | Certification | Suggested week |
| --- | --- | --- | --- |
| `trial` `free-tier` `needs-licence` | 4 h | AB-620, AB-410 | 3 |

**What you will be able to do:**

- add a prebuilt connector as a tool, and choose whose credentials it runs with;
- build an agent flow that the agent calls, and keep it inside the response time limit;
- connect the agent to your own API, as a custom connector and as a REST API tool, and compare the two;
- write tool descriptions and inputs that the planner uses correctly, and that a user cannot abuse.

**Before you start:**

- [Module 03](../03-topics-and-prompts/README.md): the **Raise a request** topic exists.
- For tasks 4 to 6: the asset API is running. Either run `azd up` ([module 00](../00-setup/README.md)), or use your own existing Azure Function host (see "Choose your setup" in module 00).
- No Azure at all? Do tasks 1 to 3 and 7, and run the asset API locally with `func start` to read its responses. A custom connector needs a URL that Power Platform can reach, so tasks 5 and 6 need a deployed API.

## 1. The idea in plain words

Knowledge lets the agent **read**. Tools let it **do**: look something up in a live system, create a record, send a message.

**What a tool is** (older texts say "action" or "plugin action"): a small, described action that the planner can call, with typed inputs and outputs. The planner reads the tool's **description** to decide when to call it, and fills its **inputs** from the conversation.

**The tool types** in Copilot Studio ([Add tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent), 2026-11-16):

- **Prebuilt connector:** one action of a Power Platform connector, for example "Send an email (V2)" from Office 365 Outlook.
- **Custom connector:** your own API, described with an OpenAPI file and wrapped as a connector.
- **Agent flow:** a Power Automate style flow that the agent calls. Good for several steps in a fixed order.
- **Prompt:** you built one in module 03.
- **REST API:** your own API, added straight from an OpenAPI file. This tool is in **preview**.
- **Model Context Protocol (MCP):** a server with many tools. [Module 07](../07-mcp-tools/README.md).
- **Computer use:** the agent operates a user interface. Not in this course. The [platform map](../../docs/platform-map.md) says when it fits.

**In Fernhollow:** after this module, Fernhollow Help can:

- check a device by its asset tag (the asset API);
- create the request from module 03 (an agent flow);
- email the user a confirmation (a prebuilt connector).

## 2. Architect depth

### Which tool type for which job

| Need | Best tool type | Why |
| --- | --- | --- |
| One call to a Microsoft or SaaS service that has a connector | Prebuilt connector | No code, supported, governed by data policies |
| Several steps in a fixed order, a rule that must not be wrong, or a write to a system | Agent flow | Deterministic. The planner decides *whether* to run it, not *how* |
| Your own API, reused by several agents or flows | Custom connector | Reusable, solution-aware, one place for auth and the definition |
| Your own API, quick start for one agent | REST API tool (preview) | Fewer steps. Preview, so not for production decisions yet |
| Many tools from one service that change often | MCP server | The server owns the tool list (module 07) |

### Tool descriptions are part of your design

- "Generative orchestration uses the description to decide when to use the tool" ([Add tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent)).
- Write it as "Use this tool to ... Do not use it to ...". Name the inputs it needs.
- Keep the number of tools small. The limit is 128 tools per agent, and the page recommends 25 to 30.

### Inputs: AI-filled or fixed

Each input has **Fill using**:

- **Dynamically fill with AI** (the default): the planner fills it from the conversation.
- **Custom value:** you set it, for example from a variable.

**The rule:** any input that decides *whose* data is read or written must not be AI-filled. If the owner email for "list my devices" is AI-filled, any user can type "list the devices of Malik Osei" and get them. Set it from the signed-in user instead ([module 09](../09-identity/README.md) covers identity).

### Whose credentials does the tool use?

A connector tool runs with one of two credentials ([Connector tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-connectors), 2026-08-18):

| Option | Who the call runs as | Use it when | Watch out |
| --- | --- | --- | --- |
| **End user credentials** (the default) | The person chatting | The user should see only what they may see, for example their own mailbox | Each user signs in to the connection on first use |
| **Maker-provided credentials** | The connection the maker created | A shared service account or an API key, for example the asset API's function key | Every user gets the maker's access. Needs an authenticated channel |

Record the choice for every tool. It is an architecture decision, and the threat model must show it.

### Ask before acting

**Ask the end user before running** is off by default. Turn it on for any tool that changes something the user cannot undo: sending an email, creating a request, approving a purchase.

### Agent flows: time limits and cost

From [Create an agent flow](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-flow-create) (2026-10-28) and [Agent flows overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-overview) (2026-11-03):

- **Trigger:** "When an agent calls the flow". **Reply:** the "Respond to the agent" action.
- **100 seconds:** the flow must respond within the 100-second action limit. Actions after the response can keep running, up to the 30-day flow run limit.
- **Newer option, asynchronous response:** in environments on Microsoft's new infrastructure, a flow can work longer and then send its answer back into the chat. It is supported in Teams, not in Microsoft Copilot or on the phone ([source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/flow-asynchronous-response), 2026-10-17). This course uses "respond first", because it works everywhere.
- The **Asynchronous response** setting of the respond action must be **Off** (under Networking).
- **Cost:**
  - Every flow action uses Copilot Studio capacity: 13 credits per 100 actions ([Copilot Credits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management), 2026-11-24).
  - The tool call itself is charged too: one agent action (5 credits) under generative orchestration.
  - **Testing is free:** running the flow in the flow designer or from the agent's test chat does not use capacity.

**Design pattern for slow work:** respond to the agent first with "request REQ-1042 is created, you will get an email", then do the slow steps after the response.

### Licensing: what you need for which tool

| Tool | What the docs say |
| --- | --- |
| Standard connectors (for example SharePoint, Office 365 Outlook) | "Included with all Copilot Studio plans" ([Connector tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-connectors)) |
| Premium connectors | "Available in select Copilot Studio plans" (same page) |
| Custom connectors in Power Automate flows | Need a premium licence; Microsoft 365 licences cover standard connectors only ([Power Automate licence types](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types)) |
| Agent flows | "A license that includes the use of flows in Copilot Studio" ([Create an agent flow](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-flow-create)) |
| REST API tool (preview) | "Maker-level credentials, and a Copilot Studio license" ([REST API tool](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-rest-api), 2026-09-13) |

**Not confirmed in this course yet:** whether a Copilot Studio trial alone can run a custom connector tool. Task 5 is labelled `needs-licence` until a real test shows otherwise (see [verification](../../docs/verification.md)).

### Where configuration lives

- The asset API URL is the environment variable `fhw_AssetApiBaseUrl`, filled by the setup script from `azd` when the API is already deployed, or set by you after `azd up` (module 00, task 6) ([ADR 0006](../../docs/architecture/adr/0006-config-through-env-vars-and-connection-refs.md)).
- Every connection a tool or flow uses goes through a **connection reference** in the solution. The deployment settings file links it to a real connection in each environment. That is why `ConnectionReferences` exists in `src/solutions/deployment-settings.template.json`.
- The function key lives only in the connection. It is never in the repo or the solution.

## 3. How it fits

```mermaid
flowchart LR
  user([User in Teams]) --> agent[Fernhollow Help<br/>planner]
  agent -- "Use to check one device" --> cc[Custom connector tool<br/>GetAsset]
  cc -- "x-functions-key<br/>maker-provided" --> api[Azure Function<br/>asset API]
  agent -- topic Raise a request --> flow[Agent flow<br/>Create Fernhollow request]
  flow --> list[(SharePoint list<br/>Fernhollow requests)]
  flow -- reads --> ev[[env var<br/>fhw_ApprovalLimitEur]]
  agent -- "ask first" --> mail[Prebuilt connector<br/>Office 365 Outlook]
  mail -- end user credentials --> inbox([User's mailbox])
```

Module 05 moves the requests from the SharePoint list to a Dataverse table. Module 06 adds the approval.

## 4. Tasks

### Task 1: Map the tools before you build

**Cost:** `free-tier` · **Time:** 15 min

1. Copy this table into `docs/design/tools-<your-handle>.md` in your fork.
2. Fill one row per tool: name, type, description (first draft), inputs and how each is filled, credentials, ask before running (yes or no), and estimated credits per call.

| Tool | Type | Description | Inputs (fill using) | Credentials | Ask first | Credits per call |
| --- | --- | --- | --- | --- | --- | --- |
| Check a device | Custom connector | | | | | |
| Create request | Agent flow | | | | | |
| Email a confirmation | Prebuilt connector | | | | | |

**Verify:**

- Every input that selects *whose* data is set as a custom value, not filled by AI.
- Every tool that changes something has "Ask first: yes".

### Task 2: A prebuilt connector tool with end user credentials

**Cost:** `trial` · **Time:** 20 min

1. In Fernhollow Help, open **Tools**, **Add a tool**, and choose the **Office 365 Outlook** connector, action **Send an email (V2)**.
2. Description: "Use this tool to email the user a copy of a request they just raised. Do not use it to email anyone else."
3. Set **To** to a custom value: the signed-in user's email. Leave **Subject** and **Body** filled by AI.
4. Keep **End user credentials**. Turn on **Ask the end user before running**.

**Verify:**

- In the test pane, "email me a summary of my request" asks for confirmation, then sends the email to you.
- "Email this to `malik.osei@fernhollow.example`" does not send to that address.

### Task 3: An agent flow that creates the request

**Cost:** `trial` · **Time:** 50 min

1. Create a SharePoint list **Fernhollow requests** with these columns: Title, Category (choice: IT, HR, Procurement), Urgency (choice: Low, Normal, Urgent), AssetTag (text), AmountEur (number), Status (choice: New, Needs approval).
2. In the **FernhollowAgents** solution, create an agent flow named **Create Fernhollow request**:
   1. Trigger: **When an agent calls the flow**, with inputs Category, Description, Urgency, AssetTag and AmountEur.
   2. Read the environment variable `fhw_ApprovalLimitEur`.
   3. Set Status to **Needs approval** when Category is Procurement and AmountEur is above the limit. Otherwise set it to **New**.
   4. Create the list item.
   5. **Respond to the agent** with the item ID and the status.
3. In the **Raise a request** topic from module 03, add the input `AmountEur` (number): "Total value of the purchase in EUR without VAT". Ask for it only when Category is Procurement, and send 0 otherwise.
4. In the same topic, call the flow after the user confirms. Show the request ID and status in the final message.

**Verify:**

- "We need 4 torque wrenches for the North site, about 2,400 EUR" creates an item with Status **Needs approval**.
- A 120 EUR request gets Status **New**.
- Change `fhw_ApprovalLimitEur` to 3000 in the environment. The same 2,400 EUR request now gets **New**, without editing the flow.
- **Set it back to 500 before you continue.** Modules 05 and 06 expect 500.

### Task 4: Get the asset API ready

**Cost:** `free-tier` · **Time:** 15 min

1. If you have not yet, deploy with `azd up` (free profile), or point the kit at your own Function host.
2. Check health: `curl <ASSET_API_BASE_URL>/health`.
3. Get the function key and keep it in your password manager, not in a file:

   ```powershell
   az functionapp keys list -g <resource group> -n <function app>
   ```

4. Look up one asset: `curl -H "x-functions-key: <key>" <ASSET_API_BASE_URL>/assets/FHW-104233`.
5. Write the ready-to-import connector to `out/connector/` (git-ignored):

   ```powershell
   python scripts/render_connector.py
   ```

**Verify:** the asset call returns the Field Tab 10 with `under_warranty`, and `out/connector/apiDefinition.swagger.json` has your host.

### Task 5: The asset API as a custom connector tool

**Cost:** `needs-licence` · **Time:** 60 min

1. In the **FernhollowAgents** solution, add **New**, **Automation**, **Custom connector**, then **Import an OpenAPI file**. Choose `out/connector/apiDefinition.swagger.json`.
2. On the **Security** page, check that the API key parameter is `x-functions-key` in the header. Create the connector.
3. In Fernhollow Help, **Add a tool**, **Custom connector**, and choose **GetAsset**.
4. Description: "Use this tool to check one Fernhollow device by its asset tag (FHW- and 6 digits): model, owner region, status and warranty. Do not use it for policy questions."
5. Create the connection with the function key. Under **Credentials to use**, choose **Maker-provided credentials**: one key is shared, so users must not each type it.
6. Make sure the solution has a **connection reference** for the connector.

**Verify:**

- "Is my tablet FHW-104233 still under warranty?" calls GetAsset once and answers with the date.
- "What is the laptop replacement cycle?" answers from knowledge and does **not** call the tool (check the activity map).
- "FHW-12" gets a format message, not a call to the API.

**Now close the gap.** The user can type any tag, and the API returns the owner of any device. So the planner must not call this tool directly:

1. On the tool, clear **Allow agent to decide dynamically when to use the tool**. Now it runs only when a topic calls it ([Add tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent), 2026-11-17).
2. Create a topic **Check my device** with the input `AssetTag`. Give the topic the tool description from step 4, and add "Only for the user's own device".
3. In the topic, check the tag format and call GetAsset.
4. Add a condition that compares the owner with the signed-in user, for example `Lower(<GetAsset owner_email>) = Lower(System.User.Email)`.
5. **If they match,** show the model, status and warranty date. **If not,** say "I can only show your own devices. For others, contact the IT service desk." Do not say whose device it is.
6. Check that the tool does not write its own answer to the user, so the topic decides what is shown.

**Verify the gap is closed:**

- "Is FHW-104233 still under warranty?" is now refused: you are not Aino Virtanen.
- To see the other path, put **your own** test address as `owner_email` of one device in `sample_assets.json`, run `azd deploy`, and ask again. Then undo it with `git checkout -- src/azure/asset_api/sample_assets.json` and run `azd deploy` again. Never commit your address.

### Task 6: The same API as a REST API tool, and compare

**Cost:** `needs-licence` · **Time:** 30 min

1. **Add a tool**, **New tool**, **REST API**. Upload the same `out/connector/apiDefinition.swagger.json`. This tool type is in preview.
2. Choose **API key** authentication: header, name `x-functions-key`.
3. Select only **ListAssetsForOwner**. Set the **owner** input to a custom value, not filled by AI.
4. Open the solution and write down what the REST API tool created. Check whether a custom connector appeared.

**Verify:** write a short comparison in your design file covering:

- steps to set up;
- what lands in the solution;
- how the key is stored;
- preview status;
- your choice for production.

### Task 7: Credentials and threat model review

**Cost:** `free-tier` · **Time:** 15 min

1. For each tool from task 1, fill the **Credentials** and **Ask first** columns with what you actually built.
2. Read the [threat model](../../docs/architecture/threat-model.md). Add one line to your design file for each tool:
   - What could go wrong? For example, a prompt injection makes the agent email someone else.
   - Which setting stops it?

**Verify:** every tool has a named control. "The model will not do that" is not a control.

### Task 8: Export and read your diff

**Cost:** `needs-licence` · **Time:** 15 min

Export and unpack the solution ([CONTRIBUTING.md, step 5](../../CONTRIBUTING.md#5-export-your-work-as-readable-source)). Find these in `git diff`:

- the flow;
- the custom connector;
- the connection references;
- the tools.

**Verify:**

- No function key, connection ID or environment URL appears in the diff. Run `python scripts/check_repo.py secrets env-urls`.
- The connector `host` in the unpacked source is the one you will replace per environment, not a secret.

## 5. Common mistakes

| Mistake | What happens | Fix |
| --- | --- | --- |
| Tool description is just the operation name ("GetAsset") | The planner calls it for the wrong questions, or never | "Use this tool to ... Do not use it to ..." |
| Owner or recipient filled by AI | A user reads or emails someone else's data | Set it as a custom value from the signed-in user |
| GetAsset open to the planner | Anyone can read any device by its tag | Call it only from a topic that checks the owner |
| API key tool left on end user credentials | Every user is asked for the function key | Maker-provided credentials, and know that everyone shares that access |
| Slow work before "Respond to the agent" | The 100-second limit is hit and the user sees an error | Respond first, continue after the response |
| Approval limit typed into the flow | Changing it needs a new release | Read `fhw_ApprovalLimitEur` |
| Function key pasted into the OpenAPI file or a topic | The key is in the solution and in Git | The key goes only into the connection |
| A tool for every operation the API has | The planner gets confused, and costs go up | Add only the operations the agent needs |

## 6. Interview questions

1. *Agent flow or custom connector tool?* A custom connector is one call to one API, reusable across agents and flows. An agent flow runs several steps in a fixed order, applies rules and writes data. Often a flow uses a custom connector inside it.
2. *End user or maker-provided credentials?* End user when the user's own permissions must limit what they see. Maker-provided for a shared service identity or key, accepting that every user gets that access. Record it per tool and show it in the threat model.
3. *An agent flow sometimes takes 3 minutes. What happens and what do you do?* It must respond within 100 seconds. Respond first with a reference number, keep processing after the response, and notify the user when done.
4. *How do you stop the planner calling a tool it should not?* A precise description with "do not use for", few tools, custom values for sensitive inputs, ask-before-running for actions, and routing questions in the eval set.
5. *What does a tool call cost?* Under generative orchestration, one agent action (5 credits) plus, for an agent flow, 13 credits per 100 flow actions. Test runs in the test chat are free. Check the current rates on Microsoft Learn before quoting them.

## 7. Certification mapping

| Exam | Skill area |
| --- | --- |
| AB-620 | Extend agents with tools: connectors, agent flows, REST API, custom connectors; authentication for tools |
| AB-410 | Build automations and integrate data with connectors and custom connectors |
| APL-6006 | Add actions to an agent |

## 8. Challenges

[CHALLENGES.md](CHALLENGES.md)

## Sources

- [Add tools to an agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-tools-custom-agent) (2026-11-16)
- [Use connectors as tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-connectors) (2026-08-18)
- [Agent flows overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-overview) (2026-11-03)
- [Create an agent flow](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-flow-create) (2026-10-28)
- [REST API tool (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-rest-api) (2026-09-13)
- [Custom connectors](https://learn.microsoft.com/en-us/connectors/custom-connectors/) (2026-11-16)
- [Power Automate licence types](https://learn.microsoft.com/en-us/power-platform/admin/power-automate-licensing/types)
- [Copilot Credits rates](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) (2026-11-24)
