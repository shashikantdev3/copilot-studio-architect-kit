# Glossary

Every term used in this repo, in plain English. Old product names are in brackets. For the full list, see [old names and new names](names-old-and-new.md).

| Term | Meaning |
| --- | --- |
| **A2A (Agent2Agent protocol)** | An open protocol that lets agents from different platforms call each other. Copilot Studio can connect to A2A agents. |
| **Access level** | How far a security role privilege reaches in Dataverse: None, User (own rows), Business Unit, Parent: Child Business Unit, or Organization. |
| **Activity map** | A view in the Copilot Studio test pane that shows what the planner chose for each message: topic, knowledge, tool or agent. |
| **ADR (architecture decision record)** | A short document that records one design decision: context, options, choice and consequences. |
| **Advanced connector policy** | A newer kind of data policy: a list of allowed connectors, set on an environment group. It can also cover MCP servers. |
| **Agent** | A Copilot Studio bot: instructions, a model, knowledge, tools and topics working together. |
| **Agent 365 (Microsoft Agent 365)** | Microsoft's product for registering, governing and securing agents across an organization, managed in the Microsoft 365 admin center. |
| **Agent evaluation** | The Copilot Studio feature that runs a test set against an agent and scores the answers. |
| **Agent flow** | A Power Automate-style flow that an agent calls as a tool, billed on Copilot Studio capacity. Deterministic: the same steps every time. |
| **ALM (application lifecycle management)** | How changes move from development to test to production: solutions, source control, pipelines, versions. |
| **Application user** | A service principal (an app identity) added to a Power Platform environment, so scripts and pipelines can sign in without a person. |
| **Approvals connector** | The Power Automate connector with "Start and wait for an approval". Approvers answer in Teams, Outlook or the Power Automate portal. |
| **Authenticate with Microsoft** | The agent authentication option that signs users in with their Entra ID account. Required for the Teams and Microsoft 365 channel. |
| **Autonomous agent** | An agent that starts from an event trigger (a new row, a file, a schedule) instead of a chat message. |
| **azd (Azure Developer CLI)** | A command-line tool that deploys an app and its Azure resources from a template with `azd up`, and removes them with `azd down`. |
| **Azure AI Search (Foundry IQ since November 2026)** | Azure's search service for keyword, vector and hybrid search. Often the retrieval part of RAG. |
| **Basic User** | The built-in Dataverse security role with the minimum privileges for the core tables. Custom roles are added on top of it. |
| **Bicep** | Azure's language for describing infrastructure as code. |
| **Business unit** | A Dataverse unit that groups users and rows, so access can be limited to one part of an organization, such as a region. |
| **Child agent** | An agent defined inside another agent, used for one sub-task. |
| **Choice column** | A Dataverse column with a fixed list of values, such as Low, Normal, Urgent. |
| **Citation** | The reference to the source document an answer came from. |
| **Classic experience** | The older look of Copilot Studio, for agents on the standard harness. Opened from the three dots at the bottom of the side bar. |
| **Classic orchestration** | The older way agents choose a topic: by matching trigger phrases. |
| **CoE (Center of Excellence)** | A small team and set of standards that help an organization use Power Platform well. The CoE Starter Kit is no longer actively maintained; the admin center now has the core features. |
| **Column security profile** | A Dataverse setting that grants Read, Read unmasked, Update or Create on secured columns. System administrators always see secured data. |
| **Confused deputy** | A helper with more rights than the person who gives the order. It happens when a tool uses the maker's credentials for data that should depend on the user. |
| **Connected agent** | Another published Copilot Studio agent in the same environment that this agent can call. |
| **Connection** | Saved sign-in details for one connector, owned by a user or a service principal. |
| **Connection reference** | A pointer in a solution to "a connection of this connector type". Each environment maps it to a real connection. |
| **Connector** | A wrapper around an API so Power Platform can call it. Standard or premium; custom connectors are your own. |
| **Content moderation** | The setting that controls how strictly harmful content is blocked: Low to High (default High). |
| **Copilot connector (formerly Microsoft Graph connector)** | Brings outside content into Microsoft 365, so that Copilot can search it. Not the same as a Power Platform connector. |
| **Copilot Credits (formerly messages)** | The unit Copilot Studio usage is billed in, for example 2 credits for a generative answer. |
| **Copilot Studio (formerly Power Virtual Agents)** | Microsoft's low-code tool for building agents. |
| **Custom connector** | A connector you define yourself from an OpenAPI description of your API. |
| **Custom engine agent** | An agent with its own model and flow, for example a Copilot Studio agent, that is shown inside Teams or Microsoft Copilot. |
| **Data policy (formerly DLP policy)** | Rules that say which connectors can be used together, or not at all, in an environment. |
| **Dataverse (formerly Common Data Service)** | The database behind Power Platform: tables, relationships, security roles. |
| **Dataverse search** | The Dataverse search index. It must be turned on before an agent can use Dataverse tables as knowledge. |
| **Declarative agent** | An agent that runs inside Microsoft 365 Copilot, defined by instructions, knowledge and actions rather than its own runtime. |
| **Deployment settings file** | A JSON file that sets environment variable values and connection references when importing a solution. |
| **Developer environment (managed)** | A personal Power Platform environment with Managed Environments turned on. Unmanaged ones are retired. |
| **Entra Agent ID** | An identity in Entra ID for an agent. Copilot Studio creates one for every new agent. |
| **Entra ID (formerly Azure Active Directory)** | Microsoft's identity service for users, groups and app identities. |
| **Environment** | A Power Platform container for apps, flows, agents, data and settings. |
| **Environment group** | Several environments with the same rules, set in one place. |
| **Environment routing** | A setting that sends each new maker to their own developer environment, not to the default one. |
| **Environment variable** | A named setting stored in a solution, with a different value in each environment. |
| **Evaluation set (test set)** | A fixed list of questions with expected answers, used to measure an agent. |
| **Event trigger** | A Copilot Studio trigger that starts an agent when something happens. It needs generative orchestration, uses the maker's credentials, and each payload is billed. |
| **Function key** | A secret that callers send to an Azure Function with key-level authorization. |
| **Generative answer** | An answer the model writes from knowledge, as opposed to a fixed topic reply. |
| **Generative orchestration** | The planner chooses topics, tools, knowledge and agents by their descriptions. The default for new agents. |
| **Grounding** | Making the model answer from given sources instead of its own general knowledge. |
| **Hallucination** | A confident answer that is not supported by the sources. |
| **Harness** | The runtime an agent runs on in Copilot Studio: Standard, Microsoft Copilot or Customer Conversation. |
| **Human in the loop** | A design where a person makes the decisions that matter, and automation does the rest. |
| **Human review connector** | The connector with "Run a multistage approval" (preview) and "Request for information" for agent flows. |
| **Hybrid search** | Keyword search and vector search together, with one mixed list of results. |
| **Instructions** | The text that tells an agent its purpose, tone and limits on every turn. |
| **Keyword search** | Search that compares words. Strong for codes and names, weak when people use other words. |
| **Knowledge source** | A place an agent can retrieve answers from: files, SharePoint, Dataverse, websites, Azure AI Search and others. |
| **Lookup column** | A Dataverse column that points to a row in another table, creating a relationship. |
| **Managed Environments** | A set of governance features for environments: sharing limits, pipelines, solution checker and others. Turning it on requires premium licences for active users. |
| **Managed solution** | A locked solution used in test and production. It cannot be edited there. |
| **MCP (Model Context Protocol)** | An open protocol for giving agents tools and resources from a server. Copilot Studio supports Streamable HTTP MCP servers. |
| **Microsoft 365 Agents Toolkit (formerly Teams Toolkit)** | A developer toolkit for building declarative agents and apps for Microsoft 365 Copilot and Teams. |
| **Microsoft Foundry (formerly Azure AI Foundry)** | Azure's platform for models, agents and evaluation; the pro-code sibling repo's main tool. |
| **Multistage approval** | An approval with several manual or AI stages and conditions between them. Preview in Copilot Studio agent flows. |
| **On-behalf-of** | A sign-in pattern: a service calls the next service with the rights of the user, not with its own. |
| **pac (Power Platform CLI)** | The command-line tool for Power Platform: sign in, pack, import, export, solutions, agents. |
| **Pipelines (Power Platform Pipelines)** | In-product deployment from development to test to production. Targets must be managed environments. |
| **Planner** | The part of generative orchestration that decides what to do with each message. |
| **Primary column** | The column that names a row in a Dataverse table and shows in lookups, for example the asset tag. |
| **Prompt injection** | Text that tries to make the agent ignore its instructions. **Direct**: typed by the user. **Indirect**: hidden in a document or tool result. |
| **Publisher and prefix** | The owner of a solution, and the short prefix (`fhw`) added to every component name it creates. |
| **Purview** | Microsoft's product for data protection and audit. Its audit log records who talked to which agent and when. |
| **RAG (retrieval-augmented generation)** | Retrieve relevant passages from your documents, then have the model answer from them with citations. |
| **Release gate** | A check that stops a release when the results are too low. |
| **Request for information** | A Human review action that pauses an agent flow and emails people a short form. The first response is used. |
| **Sandbox environment** | A non-production environment for building and testing, which can be reset or copied. |
| **Security role** | A set of Dataverse privileges (Create, Read, Write and others) with access levels, given to users or teams. |
| **Service principal** | An app identity in Entra ID, used by scripts and pipelines instead of a person. |
| **Solution** | A package of Power Platform components (agents, flows, tables, variables) that can be exported and imported. |
| **Solution Checker** | A Microsoft service that scans a solution for problems and bad practice. |
| **Streamable HTTP** | The MCP transport Copilot Studio supports. The older SSE transport is no longer supported. |
| **Table ownership** | Whether a Dataverse table's rows belong to a user or team, or to the organization. Chosen when the table is created and cannot be changed. |
| **Tool** | An action that an agent can take: a connector action, a flow, a prompt, an API or an MCP server. Older texts say "action". |
| **Topic** | A fixed conversation path in Copilot Studio, with a trigger and steps. |
| **Unmanaged solution** | An editable solution, used in development and kept in source control. |
| **Vector search** | Search that compares meaning. Text is turned into numbers (an embedding), and close numbers mean similar text. |
