# Interview prep

Practice for AI engineer and AI architect interviews on Copilot Studio and Power Platform. There are two parts:

- **60-second cards:** explain one concept quickly and correctly.
- **System design scenarios:** a whiteboard problem with a model answer.

The model answers are one good answer, not the only one. Say your assumptions out loud, give trade-offs, and name what you would measure.

**More questions, by topic.** Section 6 of each module has short questions with answers:

| Topic | Module |
| --- | --- |
| Tools, credentials, slow flows | [04](../modules/04-tools/README.md#6-interview-questions) |
| Dataverse, roles, approvals | [05](../modules/05-dataverse-and-security/README.md#6-interview-questions), [06](../modules/06-automation-and-human-in-the-loop/README.md#6-interview-questions) |
| MCP | [07](../modules/07-mcp-tools/README.md#6-interview-questions) |
| One agent or several | [08](../modules/08-multi-agent/README.md#6-interview-questions) |
| Identity | [09](../modules/09-identity/README.md#6-interview-questions) |
| Microsoft 365 Copilot | [10](../modules/10-microsoft-365-copilot/README.md#6-interview-questions) |
| Search and Azure | [11](../modules/11-fusion-with-azure/README.md#6-interview-questions) |
| Evaluation and monitoring | [12](../modules/12-quality-and-observability/README.md#6-interview-questions) |
| Attacks and responsible AI | [13](../modules/13-responsible-ai-and-security/README.md#6-interview-questions) |
| Releases and governance | [14](../modules/14-alm/README.md#6-interview-questions), [15](../modules/15-governance/README.md#6-interview-questions) |
| Cost and design reviews | [16](../modules/16-architecture-practice/README.md#7-interview-questions) |

## Part 1. Explain it in 60 seconds

### Generative vs classic orchestration

**Classic orchestration:**

- matches the user's words to trigger phrases on topics;
- cheap and predictable, but brittle.

**Generative orchestration:**

- lets a planner choose topics, tools, knowledge and other agents from their descriptions;
- handles new wordings;
- needed for MCP, event triggers and multi-agent work.

The architect's job is to write precise descriptions and keep fixed processes in topics.

### RAG

**How it works:** split documents into chunks and index them. For each question, retrieve the best chunks. The model answers only from those chunks, with citations.

**Why:**

- answers stay current without retraining;
- answers can be checked.

**Risks:**

- stale or over-shared content;
- invented answers when nothing relevant is found.

**Controls:** source ownership, permissioned sources, ungrounded answers off, and a test set.

### Solutions, environment variables and connection references

- **A solution** packages agents, flows and tables so they move between environments.
- **Environment variables** hold values that differ per environment.
- **Connection references** point to "a connection of this type", which each environment maps to a real connection.

Together they make one package deployable to dev, test and prod without edits.

### Managed Environments

**What it is:** a governance feature set for environments:

- sharing limits;
- solution checker enforcement;
- pipelines;
- usage insights;
- IP firewall and more.

**The catch:** every active user then needs a premium licence or a pay-as-you-go meter. From February 2027, unlicensed users are blocked. Plan licences first.

### MCP in Copilot Studio

**What MCP is:** the Model Context Protocol lets a server offer tools and resources to agents.

**In Copilot Studio:**

- you add an MCP server with a wizard or a custom connector;
- only Streamable HTTP is supported;
- auth is none, API key or OAuth;
- it needs generative orchestration;
- data policies apply.

**Why it matters:** one MCP server can serve Copilot Studio and pro-code agents alike.

### Copilot Credits

Copilot Studio usage is billed in credits:

- a classic answer is 1;
- a generative answer is 2;
- a tool action is 5;
- tenant graph grounding is 10.

**Ways to pay:** prepaid packs or pay-as-you-go through Azure.

**Free cases:**

- Microsoft 365 Copilot users' employee-facing use is not charged;
- test-chat flow runs are free.

Use per-agent limits and measure credits per conversation.

## Part 2. System design scenarios

### Scenario 1: Employee help agent for 1,800 staff (the Fernhollow design)

**Level:** architect ([role levels](role-levels.md))

**Ask:** "Design an agent for IT, HR and procurement questions and requests for 1,800 employees, most of them field workers in Teams."

**Model answer outline:**

1. **Clarify:**
   - channels;
   - licences users already have;
   - which processes need approvals;
   - data sensitivity;
   - success measures.
2. **Approach:**
   - **Agent:** a Copilot Studio agent ([ADR 0002](architecture/adr/0002-copilot-studio-vs-declarative-vs-pro-code.md)), because many users lack Microsoft 365 Copilot and the work needs processes and Dataverse.
   - **Orchestration:** generative, with topics for fixed processes ([ADR 0001](architecture/adr/0001-generative-orchestration-with-few-topics.md)).
3. **Knowledge:** SharePoint for policies (permissions follow the user), Dataverse for vendors and assets. Azure AI Search only if the corpus grows ([ADR 0003](architecture/adr/0003-knowledge-source-choice.md)).
4. **Actions:**
   - agent flows write requests to Dataverse;
   - approvals are done by people through the Approvals connector;
   - the agent never approves.
5. **Security:**
   - Authenticate with Microsoft;
   - end-user credentials on tools;
   - data policies block anonymous chat and unknown connectors ([threat model](architecture/threat-model.md)).
6. **ALM and governance:**
   - two solutions;
   - environment variables;
   - dev, test, prod as managed environments;
   - pipeline with an evaluation gate ([governance](architecture/governance.md)).
7. **Cost:** about 7 credits per conversation and 22,000 credits a month, so one pack plus pay-as-you-go overflow, with per-agent limits ([cost model](architecture/cost-model.md)).
8. **Measure:**
   - eval pass rate;
   - credits per conversation;
   - requests resolved without a human.

### Scenario 2: "Should we build this in Copilot Studio or pro-code?"

**Level:** senior ([role levels](role-levels.md))

**Model answer outline:** compare on:

- users and channels;
- licences;
- process vs reasoning needs;
- control over retrieval and evaluation;
- team skills;
- ALM;
- cost model.

**Fusion is common:** a Copilot Studio front end calls a pro-code API or MCP server for the heavy parts (module 11). Give a concrete rule, for example: "If retrieval quality needs custom chunking, ranking and its own evaluation pipeline, put retrieval in Azure AI Search and expose it as a tool or knowledge source."

### Scenario 3: Governing 200 makers

**Level:** principal ([role levels](role-levels.md))

**Model answer outline:**

- **Environments:** environment routing to managed developer environments, and a shared sandbox per team.
- **Data policies:** tenant and environment data policies, plus advanced connector policies for MCP once GA.
- **Licences:** planned before Managed Environments are turned on.
- **Sharing:** limited to security groups.
- **ALM:** pipelines to test and prod.
- **Monitoring:** inventory reviews, Purview audit, credit limits per agent.
- **CoE:** a light CoE with intake, standards and metrics.

### Scenario 4: An autonomous agent that processes incoming purchase requests

**Level:** senior ([role levels](role-levels.md))

**Model answer outline:**

- **Trigger:** an event trigger that runs with maker credentials, so scope them tightly.
- **Billing:** each event is billed, so filter events before they reach the agent.
- **Human in the loop:** multi-stage approvals for amounts above the limit. Read the limits from environment variables.
- **Audit:** every decision is recorded.
- **Testing:** test with recorded sample events; red-team with malicious request text (indirect prompt injection).

### Scenario 5: Inheriting 140 agents with no owners

**Level:** principal ([role levels](role-levels.md))

**Ask:** "You join as the principal architect. The tenant has 140 Copilot Studio agents in 30 environments. Half have no owner, and the Copilot Credit bill doubled last quarter. What do you do in the first 90 days?"

**Model answer outline:**

1. **Weeks 1 to 2, see it:**
   - an inventory of agents, owners, environments, channels, tools and credit use per agent;
   - flag agents with no owner, no use in 60 days, or maker-provided credentials on sensitive connectors.
2. **Weeks 3 to 6, stop the bleeding:**
   - per-agent credit limits;
   - contact owners and set a retirement date for orphaned agents;
   - tighten data policies on the default environment.
3. **Weeks 7 to 12, build the system:**
   - an environment strategy (routing, groups, Managed Environments);
   - an intake and review process;
   - a tool standard (see challenge [C04.5](../modules/04-tools/CHALLENGES.md));
   - a monthly portfolio review with credit use per agent.
4. **Report:** a one-page update for executives with:
   - cost trend;
   - agents retired;
   - risk closed;
   - value delivered by the top 10 agents.

Do you have a good scenario from a public source or your own practice? See [CONTRIBUTING.md](../CONTRIBUTING.md). Never use a real interview question that you promised to keep secret.
