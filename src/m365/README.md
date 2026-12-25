# Microsoft 365 Copilot agents

| Folder | What it is | Used in |
| --- | --- | --- |
| [request-writer](request-writer/declarativeAgent.json) | A declarative agent that turns a problem into a complete service request. Text only: no data source, no action | [Module 10](../../modules/10-microsoft-365-copilot/README.md) |

**One source, two ways to use it:**

- Copy the texts into **Agent Builder** in Microsoft 365 Copilot (no tools needed).
- Put the file into a project of the Microsoft 365 Agents Toolkit, which adds the app package around it.

The rules in the instructions come from the [service requests guide](../knowledge/company-service-requests-guide.md). `test_m365_agent.py` compares the two and checks the limits of the declarative agent schema 1.9. The agent has not been installed in a real tenant yet ([verification](../../docs/verification.md), item 54).
