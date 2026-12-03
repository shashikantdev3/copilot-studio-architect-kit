# Glossary

Every term used in this repo, in plain English. Old product names are in brackets, so you can match them to older articles.

| Term | Meaning |
|---|---|
| **A2A (Agent2Agent protocol)** | An open protocol that lets agents from different platforms call each other. Copilot Studio can connect to A2A agents. |
| **Activity map** | A view in the Copilot Studio test pane that shows what the planner chose for each message: topic, knowledge, tool or agent. |
| **ADR (architecture decision record)** | A short document that records one design decision: context, options, choice and consequences. |
| **Agent** | A Copilot Studio bot: instructions, a model, knowledge, tools and topics working together. |
| **Agent 365 (Microsoft Agent 365)** | Microsoft's product for registering, governing and securing agents across an organization, managed in the Microsoft 365 admin center. |
| **Agent evaluation** | The Copilot Studio feature that runs a test set against an agent and scores the answers. |
| **Agent flow** | A Power Automate-style flow that an agent calls as a tool, billed on Copilot Studio capacity. Deterministic: the same steps every time. |
| **ALM (application lifecycle management)** | How changes move from development to test to production: solutions, source control, pipelines, versions. |
| **Application user** | A service principal (an app identity) added to a Power Platform environment, so scripts and pipelines can sign in without a person. |
| **Authenticate with Microsoft** | The agent authentication option that signs users in with their Entra ID account. Required for the Teams and Microsoft 365 channel. |
| **azd (Azure Developer CLI)** | A command-line tool that deploys an app and its Azure resources from a template with `azd up`, and removes them with `azd down`. |
| **Azure AI Search (Foundry IQ)** | Azure's search service for keyword, vector and hybrid search. Often the retrieval part of RAG. |
| **Bicep** | Azure's language for describing infrastructure as code. |
| **Child agent** | An agent defined inside another agent, used for one sub-task. |
| **Citation** | The reference to the source document an answer came from. |
| **Classic orchestration** | The older way agents choose a topic: by matching trigger phrases. |
| **CoE (Center of Excellence)** | A small team and set of standards that help an organization use Power Platform well. The CoE Starter Kit is no longer actively maintained; the admin center now has the core features. |
| **Connected agent** | Another published Copilot Studio agent in the same environment that this agent can call. |
| **Connection** | Saved sign-in details for one connector, owned by a user or a service principal. |
| **Connection reference** | A pointer in a solution to "a connection of this connector type". Each environment maps it to a real connection. |
| **Connector** | A wrapper around an API so Power Platform can call it. Standard or premium; custom connectors are your own. |
| **Content moderation** | The setting that controls how strictly harmful content is blocked: Low to High (default High). |
| **Copilot Credits (formerly messages)** | The unit Copilot Studio usage is billed in, for example 2 credits for a generative answer. |
| **Copilot Studio** | Microsoft's low-code tool for building agents. |
| **Custom connector** | A connector you define yourself from an OpenAPI description of your API. |
| **Dataverse** | The database behind Power Platform: tables, relationships, security roles. |
| **Data policy (DLP)** | Rules that say which connectors can be used together, or not at all, in an environment. |
| **Declarative agent** | An agent that runs inside Microsoft 365 Copilot, defined by instructions, knowledge and actions rather than its own runtime. |
| **Deployment settings file** | A JSON file that sets environment variable values and connection references when importing a solution. |
| **Developer environment (managed)** | A personal Power Platform environment with Managed Environments turned on. Unmanaged ones are retired. |
| **Entra ID (formerly Azure Active Directory)** | Microsoft's identity service for users, groups and app identities. |
| **Entra Agent ID** | An identity in Entra ID for an agent. Copilot Studio creates one for every new agent. |
| **Environment** | A Power Platform container for apps, flows, agents, data and settings. |
| **Environment variable** | A named setting stored in a solution, with a different value in each environment. |
| **Evaluation set (test set)** | A fixed list of questions with expected answers, used to measure an agent. |
| **Function key** | A secret that callers send to an Azure Function with key-level authorization. |
| **Generative answer** | An answer the model writes from knowledge, as opposed to a fixed topic reply. |
| **Generative orchestration** | The planner chooses topics, tools, knowledge and agents by their descriptions. The default for new agents. |
| **Grounding** | Making the model answer from given sources instead of its own general knowledge. |
| **Hallucination** | A confident answer that is not supported by the sources. |
| **Harness** | The runtime an agent runs on in Copilot Studio: Standard, Microsoft Copilot or Customer Conversation. |
| **Instructions** | The text that tells an agent its purpose, tone and limits on every turn. |
| **Knowledge source** | A place an agent can retrieve answers from: files, SharePoint, Dataverse, websites, Azure AI Search and others. |
| **Managed Environments** | A set of governance features for environments: sharing limits, pipelines, solution checker and others. Turning it on requires premium licences for active users. |
| **Managed solution** | A locked solution used in test and production. It cannot be edited there. |
| **MCP (Model Context Protocol)** | An open protocol for giving agents tools and resources from a server. Copilot Studio supports Streamable HTTP MCP servers. |
| **Microsoft Foundry (Azure AI Foundry)** | Azure's platform for models, agents and evaluation; the pro-code sibling repo's main tool. |
| **Microsoft 365 Agents Toolkit (formerly Teams Toolkit)** | A developer toolkit for building declarative agents and apps for Microsoft 365 Copilot and Teams. |
| **pac (Power Platform CLI)** | The command-line tool for Power Platform: sign in, pack, import, export, solutions, agents. |
| **Pipelines (Power Platform Pipelines)** | In-product deployment from development to test to production. Targets must be managed environments. |
| **Planner** | The part of generative orchestration that decides what to do with each message. |
| **Prompt injection** | Text that tries to make the agent ignore its instructions. **Direct**: typed by the user. **Indirect**: hidden in a document or tool result. |
| **Publisher and prefix** | The owner of a solution, and the short prefix (`fhw`) added to every component name it creates. |
| **RAG (retrieval-augmented generation)** | Retrieve relevant passages from your documents, then have the model answer from them with citations. |
| **Sandbox environment** | A non-production environment for building and testing, which can be reset or copied. |
| **Service principal** | An app identity in Entra ID, used by scripts and pipelines instead of a person. |
| **Solution** | A package of Power Platform components (agents, flows, tables, variables) that can be exported and imported. |
| **Solution Checker** | A Microsoft service that scans a solution for problems and bad practice. |
| **Streamable HTTP** | The MCP transport Copilot Studio supports. The older SSE transport is no longer supported. |
| **Topic** | A fixed conversation path in Copilot Studio, with a trigger and steps. |
| **Unmanaged solution** | An editable solution, used in development and kept in source control. |
