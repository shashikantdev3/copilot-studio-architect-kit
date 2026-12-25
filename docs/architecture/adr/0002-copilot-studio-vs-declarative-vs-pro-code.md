# 0002. Copilot Studio for the employee agent; declarative agent and pro-code where they fit

- **Status:** Accepted
- **Date:** 2026-12-03
- **Module:** 10, 11, 16

## Context

There are three ways to build this agent:

- **A Copilot Studio agent:** low-code, its own runtime, many channels.
- **A declarative agent for Microsoft 365 Copilot:** it runs inside Microsoft 365 Copilot with its orchestrator and models, built with Agent Builder, the Agents Toolkit or Copilot Studio.
- **A pro-code agent:** Microsoft Foundry and Agent Framework, as in the sibling repo.

## Options

| | Copilot Studio agent | Declarative agent | Pro-code agent |
| --- | --- | --- | --- |
| Who builds it | makers and architects | makers or developers | developers |
| Channels | Teams, Microsoft 365 Copilot, web, others | Microsoft 365 Copilot only | anything you build |
| Users need | no special licence to chat | Microsoft 365 Copilot licence (or pay-as-you-go for some grounding) | nothing from Microsoft 365 |
| Processes and approvals | agent flows, Dataverse, connectors | through actions | your own code |
| Control of model, retrieval, eval | medium | low | full |
| ALM | solutions and pipelines | app package | your CI/CD |

## Decision

Use a **Copilot Studio agent** for Fernhollow Help:

- most users are field staff who may not have Microsoft 365 Copilot licences;
- it needs processes (requests, approvals) and Dataverse.

The other two fit as follows:

- **Declarative agent:** a small "Fernhollow policy helper" for users who do have Microsoft 365 Copilot (module 10 challenge).
- **Pro-code:** used for heavy retrieval over technical manuals, through the sibling repo's RAG API and MCP server (module 11).

## Consequences

- Copilot Credits are a running cost. We need a cost model and per-agent limits.
- We must know where each option stops. This is a common interview question, and module 16 practises it.
