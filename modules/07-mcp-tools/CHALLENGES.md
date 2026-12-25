# Module 07 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C07.1 A third tool, designed first

- **Cost:** `free-tier`
- **Difficulty:** starter
- **Level:** `architect`

Procurement also wants to ask "Which certificate does this item need?". Add a read-only tool to the vendor server. Write its description and its error messages before you write the code.

**Done when:**

- the tool appears in `python scripts/vendor_mcp.py tools`;
- its rule comes from the purchasing policy, and a test compares the two;
- wrong input gives an error that tells the model what to send instead;
- all tests pass.

**Hints:** keep one input. Two tools with similar descriptions confuse the planner.

## C07.2 The same server with the Azure Functions MCP extension

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `architect`

Rebuild the two tools with the MCP extension for Azure Functions, next to the hand-written version.

**Done when:**

- both versions give the same answer for V-006, V-011 and V-013;
- a short table compares lines of code, keys, supported protocol versions and what happens at the next protocol change;
- you recommend one for production, with a reason;
- every new package is pinned with a hash.

**Hints:** the extension uses its own address and its own system key.

## C07.3 One vendor list, not two

- **Cost:** `needs-licence`
- **Difficulty:** advanced
- **Level:** `senior`

Vendors are in Dataverse (module 05) and in this server. Choose one source of truth and make the other one disappear or follow it.

**Done when:**

- a decision record in the ADR format names the owner, the direction of the data and what happens when the owner is offline;
- a change in the source reaches the agent, with the delay measured;
- the security role of the reader is documented and is the smallest that works.

**Hints:** the Dataverse MCP server (preview) can also create and delete rows. Decide which tools stay off.

## C07.4 An MCP approval process for a company

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `principal`

Ten teams want to connect MCP servers. Design the process that says yes quickly to safe ones and no to the rest.

**Done when:**

- a one-page form collects owner, data, tools, sign-in and exit plan;
- a rule sorts requests into low, medium and high risk, tested on three example servers;
- each risk level names who decides and in how many working days;
- the process says how a server is reviewed again, and how it is switched off in an emergency.

**Hints:** use the controls table in section 2. Say which control works per tool and which only per server.
