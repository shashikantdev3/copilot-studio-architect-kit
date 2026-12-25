# Module 08 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C08.1 Better routing questions

- **Cost:** `free-tier`
- **Difficulty:** starter
- **Level:** `architect`

The routing set has 16 questions. Real employees write shorter, messier ones. Add ten that could fool a planner.

**Done when:**

- `eval/routing-set.csv` has 10 new rows with new IDs and a reason each;
- at least three need two desks and at least two need none;
- two people routed them on paper, and you report where they disagreed;
- `python -m pytest src/azure/asset_api/tests -q` passes.

**Hints:** short words such as "approve", "access" and "order" belong to more than one desk.

## C08.2 One agent that answers for a colleague who is down

- **Cost:** `needs-licence`
- **Difficulty:** intermediate
- **Level:** `senior`

Turn off Fernhollow Procurement during a chat. Design what the user sees, and build it.

**Done when:**

- the user gets a clear message within the normal answer time, with a way to raise a request;
- no answer about buying is invented while the agent is off, shown with five test questions;
- the platform team can see that the agent was unavailable;
- your notes say how you found out what Copilot Studio does by default.

**Hints:** use the **Enabled** toggle to simulate it. A topic can hand over to an agent and continue afterwards.

## C08.3 A small A2A agent for a partner

- **Cost:** `free-tier` `needs-licence`
- **Difficulty:** advanced
- **Level:** `senior`

Build a small agent that speaks A2A and answers one question for a made-up crane supplier: "When can you deliver?". Connect Fernhollow Help to it.

**Done when:**

- the agent publishes a card at the standard address, and the wizard fills in the name and description from it;
- calls need a key, and calls without it are refused;
- your notes list exactly which data arrived with a request, with a redacted example;
- it runs without a paid model, and it is removed after the test.

**Hints:** fixed answers are enough. The point is the protocol and the data that travels.

## C08.4 Ten teams, ten agents, one front door

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

In a year, ten Fernhollow teams will each have an agent. Design how an employee finds the right one.

**Done when:**

- two designs are compared (for example one main agent, or an agent list in Teams) on speed, ownership, cost and failure;
- your design respects the rule that a main agent with connected agents cannot be connected itself;
- it says who owns the front door, who may add an agent, and what an agent must prove first;
- a one-page summary for a non-technical manager explains the choice.

**Hints:** start from what the employee types, not from the org chart.
