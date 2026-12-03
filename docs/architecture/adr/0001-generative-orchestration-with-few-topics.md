# 0001. Generative orchestration, with a few topics for fixed paths

- **Status:** Accepted
- **Date:** 2026-12-03
- **Module:** 01, 03

## Context

Copilot Studio has two orchestration modes:

- **Classic orchestration** matches trigger phrases to topics.
- **Generative orchestration** lets the model pick topics, tools, knowledge and other agents from their descriptions.

New agents use generative orchestration by default. MCP tools and event triggers need it.

Fernhollow Help has two kinds of conversation:

- **Open questions:** policy questions with many possible wordings.
- **Fixed processes:** raising a request needs the same fields every time.

## Options

1. **Classic only.** Predictable and cheap (1 credit per classic answer). But every question needs a topic, it breaks on new wording, and it cannot use MCP or triggers.
2. **Generative only.** Flexible, with less to build. But fixed processes can drift: fields get skipped and wording changes.
3. **Generative orchestration plus a few topics.** The model routes; topics own the fixed paths (greeting, raise a request, escalate to a human).

## Decision

Option 3. Good **descriptions** on every topic, tool and agent matter most, because the planner chooses by description.

## Consequences

- We test routing with the evaluation set: the right topic or tool for each test question.
- Generative answers cost 2 credits, not 1. Accepted for the quality gain. See [cost-model.md](../cost-model.md).
- Reviewers check descriptions as carefully as code.
