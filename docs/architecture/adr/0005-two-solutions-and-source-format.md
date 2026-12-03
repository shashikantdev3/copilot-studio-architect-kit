# 0005. Two solutions, Core and Agents, kept as source

- **Status:** Accepted
- **Date:** 2026-12-03
- **Module:** 00, 14

## Context

Learners send pull requests that change the agent. A reviewer must be able to read those changes. A packed solution `.zip` is unreadable in a diff.

The agent also depends on things that change slowly: the publisher, tables, security roles and environment variables. The agent itself changes every week.

## Options

1. **One solution.** Simple, but every agent change re-imports the tables, and a bad import can affect data.
2. **Two solutions:** **FernhollowCore** (publisher, tables, roles, environment variables) and **FernhollowAgents** (agents, topics, flows, connection references), which depends on Core.
3. **Many small solutions**, one per agent. Too much overhead for a course.

**For the file format:**

- **a.** packed `.zip` files;
- **b.** unpacked source, which `pac solution pack` turns back into a `.zip`.

## Decision

Option 2 with format b:

- Only unpacked source is committed.
- CI packs it on every pull request to prove it is valid.
- The setup script packs it before import.
- **Import order:** Core first, then Agents.
- **Publisher:** "Fernhollow", with prefix `fhw`.

## Consequences

- Contributors must unpack with the documented `pac` commands, or diffs become noisy. See [CONTRIBUTING.md](../../../CONTRIBUTING.md).
- A hand-written solution can pack but still fail to import. Only a real import proves it. Each first import is recorded in [verification.md](../../verification.md).
- Moving to the newer YAML "source control format" (`pac solution clone`) is tracked as a later step, once a real export confirms it.
