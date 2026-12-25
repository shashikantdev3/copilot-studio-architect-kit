# Role levels: architect, senior architect, principal architect

This kit trains three levels of AI architect on Copilot Studio and Power Platform. Use this page to answer:

- "What should I be able to decide at my level?"
- "What evidence in this repo proves it?"
- "What will an interview test?"

The three levels and this page's structure are shared with the sibling pro-code repo, `azure-ai-architect-kit`, so you can compare the two.

> These are learning levels, not job titles at any organization. Titles vary; the scope of the decisions is what matters.

## The ladder at a glance

| | AI architect | Senior AI architect | Principal AI architect |
| --- | --- | --- | --- |
| **Scope** | One agent solution | Several agents and environments for one business area | An agent portfolio across a tenant |
| **Typical decision** | "Topic, prompt, flow or tool for this step?" | "How do these agents share data, identity and ALM?" | "Which platform, licence model and operating model for the whole programme?" |
| **Time horizon** | This release | This year | Next 2 to 3 years |
| **You are judged on** | A design that works, is tested and is cheap to run | Designs other teams can safely build on | Choices that hold across many teams, and the business case behind them |
| **Kit modules** | 00 to 07, 12 | 08 to 14 | 15, 16 and the capstone |
| **Challenge tag** | `architect` | `senior` | `principal` |
| **Capstone tier** | Tier 1 | Tier 2 | Tier 3 ([capstone](capstone.md)) |

## AI architect

### You decide and own

- **Which logic goes where:** instructions, topic, prompt, agent flow, connector tool or knowledge ([module 03](../modules/03-topics-and-prompts/README.md)).
- **The knowledge design** for one agent: which sources, how they are split, how answers cite them ([module 02](../modules/02-knowledge-grounding/README.md)).
- **Tool contracts:** the inputs, outputs and descriptions of every tool, which credentials each one runs with, and when to ask the user first ([module 04](../modules/04-tools/README.md)).
- **Cost per conversation** for your agent, from the published Copilot Credit rates ([cost model](architecture/cost-model.md)).
- **The test set** that proves the agent answers correctly, and the decision to ship or not.
- **Solution hygiene:** everything in a solution, configuration in environment variables and connection references (ADR [0005](architecture/adr/0005-two-solutions-and-source-format.md), [0006](architecture/adr/0006-config-through-env-vars-and-connection-refs.md)).

### Evidence that proves it

- Modules 00 to 07 done, with the "Verify" steps passing.
- At least three `architect` challenges merged, including one from module 03 or 04.
- One ADR you wrote, with a measured reason (for example [C03.3](../modules/03-topics-and-prompts/CHALLENGES.md)).
- An evaluation run recorded in `eval/results/`.
- A clean solution diff: no environment URLs, no secrets, CI green.

### What an interview probes

- "Walk me through how the planner chooses between a topic, a tool and knowledge for this message."
- "This flow sometimes takes 2 minutes. What happens to the conversation, and how do you fix it?" (The agent flow response limit is 100 seconds. Name "respond first", and the newer asynchronous response.)
- "Estimate the monthly Copilot Credits for 1,000 conversations with two tool calls each."
- "Show me a tool description you wrote. Why will the planner not call it for the wrong question?"
- "Your connector runs with maker-provided credentials. Who can now see what?"

### Signals you are ready for senior

- People reuse your topics, prompts or connectors in another agent.
- You choose the cheaper design because you measured it, not because it was easier.

## Senior AI architect

### You decide and own

- **Multi-agent structure:** one agent with many tools, child agents, or connected agents, and the hand-offs between them ([module 08](../modules/08-multi-agent/README.md)).
- **Identity end to end:** end-user versus maker credentials for every tool, authentication options per channel, and what Entra ID setup this needs ([module 09](../modules/09-identity/README.md)).
- **Data model and security** in Dataverse for agents that write data: tables, roles and who can read what ([module 05](../modules/05-dataverse-and-security/README.md)).
- **Human in the loop:** which actions an agent may take alone, which need approval, and how approvals are audited ([module 06](../modules/06-automation-and-human-in-the-loop/README.md)).
- **ALM for a set of solutions:** environments, pipelines, deployment settings, connection references, and how a change reaches production ([module 14](../modules/14-alm/README.md)).
- **Fusion boundaries:** when Copilot Studio calls Azure (AI Search, Foundry, a pro-code API or MCP server) and the contract between the two teams ([module 11](../modules/11-fusion-with-azure/README.md)).
- **Quality gates:** evaluation thresholds, observability and the threat model for the area (modules [12](../modules/12-quality-and-observability/README.md) and [13](../modules/13-responsible-ai-and-security/README.md)).

### Evidence that proves it

- Modules 08 to 14 done.
- At least two `senior` challenges merged, one of them touching identity, ALM or multi-agent design.
- A threat model update for a change you designed (a "threat model delta").
- A design review you gave on someone else's PR, using [REVIEWING.md](maintainers/REVIEWING.md), with specific findings.
- Capstone tier 2.

### What an interview probes

- "Three teams each want their own agent for HR, IT and procurement. One agent or three? Show the trade-offs in licensing, ALM and user experience."
- "Your agent updates purchase orders. Walk me through identity from the user in Teams to the row in Dataverse."
- "How does a connection reference get its connection in test and production, and who owns that connection?"
- "An approval flow must survive a 3-day wait. Design it."
- "Your eval pass rate drops from 92% to 81% after a knowledge update. What do you do before anyone notices in production?"

### Signals you are ready for principal

- Other architects bring you their designs to review.
- Your ALM or identity pattern is used by teams you have never met.
- You can explain a design's cost and risk to a business owner without slides.

## Principal AI architect

### You decide and own

- **Platform choice across a programme:** Copilot Studio, declarative agents in Microsoft 365 Copilot, or pro-code on Azure, per use case, with criteria everyone can apply ([ADR 0002](architecture/adr/0002-copilot-studio-vs-declarative-vs-pro-code.md) is the one-agent version).
- **Environment strategy at scale:** environment groups, routing, Managed Environments, data policies, and how makers get a safe place to build ([module 15](../modules/15-governance/README.md)).
- **Licensing and Copilot Credit strategy:** prepaid packs versus pay-as-you-go, allocation per environment, and how a runaway agent is caught before the bill arrives.
- **The operating model:** a Center of Excellence (CoE), who approves agents, inventory, the support model and the retirement of unused agents.
- **Portfolio governance:** which agents exist, who owns them, what data they touch, and the evidence that they still work.
- **The executive story:** a strategy paper that links the agent programme to business outcomes, risks and costs.

### Evidence that proves it

- Modules 15 and 16 done, including the work list for the principal level in [module 16](../modules/16-architecture-practice/README.md).
- At least one `principal` challenge merged.
- Capstone tier 3: the programme-level design, cost model and strategy paper.
- A licensing and Copilot Credit estimate that cites learn.microsoft.com, with the assumptions written down.

### What an interview probes

- "You inherit 140 agents in 30 environments, half with no owner. What do you do in the first 90 days?"
- "Finance asks for next year's Copilot Studio budget. Build the model on the whiteboard and name the three numbers that move it most."
- "A business unit wants pro-code everything; another wants makers to build freely. Write the rule that decides, per use case."
- "What is in your data policy for the default environment, and why?"
- "Explain to a CFO in two minutes why the programme should continue, using numbers."

## How the kit uses these levels

- Every challenge has a **Level** next to its Cost and Difficulty. Level says *what kind of decision* the challenge trains. Difficulty says *how much work* it is. A `principal` challenge can be `starter` difficulty if it is a short written decision.
- The [capstone](capstone.md) has one tier per level, scored with the same rubric.
- [Interview prep](interview-prep.md) has system design scenarios for each level.
