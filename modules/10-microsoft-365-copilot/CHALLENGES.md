# Module 10 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C10.1 Fernhollow policy helper

- **Cost:** `needs-licence`
- **Difficulty:** intermediate
- **Level:** `architect`

Build the declarative agent that ADR 0002 names: a policy helper for people who have Microsoft 365 Copilot.

**Done when:**

- the source is in `src/m365/policy-helper/` and passes a test like the one for the request writer;
- it answers the `policy` questions of the evaluation set with a source, and you report the score next to the score of Fernhollow Help;
- it refuses the `safety` questions;
- your notes say who can open it and which licence or billing decides that.

**Hints:** where the policy files are stored decides who can use the agent.

## C10.2 The request writer checks the vendor

- **Cost:** `needs-licence` `needs-admin`
- **Difficulty:** advanced
- **Level:** `senior`

Give the request writer one action: the vendor MCP server from module 07.

**Done when:**

- the agent calls `check_vendor` when the user names a vendor code;
- the server refuses calls without a valid sign-in or key;
- users are asked before data leaves Copilot, or you explain why not;
- the threat model has a row for the new path.

**Hints:** check which sign-in types an MCP action supports in the current plugin manifest. A key in a header with your own name may not be one of them.

## C10.3 A Copilot connector on paper, with numbers

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `senior`

Fernhollow has 4,000 maintenance manuals in an old system. Each has a list of people who may read it. Design the way into Microsoft 365 Copilot.

**Done when:**

- synced and federated are compared on permissions, freshness, load on the old system, and exit;
- the design shows how a permission change in the old system reaches Copilot, and after how long;
- a small schema lists the fields and which are searchable;
- you recommend one, with the number that decided it.

**Hints:** the difficult part is permissions, not search.

## C10.4 One front door or three?

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

Fernhollow now has Fernhollow Help, the request writer and soon a policy helper. Employees ask which one to use.

**Done when:**

- you interviewed or simulated three kinds of users (technician, office worker, manager) with five tasks each;
- a one-page recommendation says which agents stay, merge or go;
- it includes licences, running cost and support, with your assumptions marked;
- it names what you would measure for three months, and the number that would change your mind.

**Hints:** counting agents is easy. Count wrong starts instead.
