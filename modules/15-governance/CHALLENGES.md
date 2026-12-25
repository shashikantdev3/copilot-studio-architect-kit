# Module 15 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C15.1 The monthly review as a script

- **Cost:** `free-tier`
- **Difficulty:** starter
- **Level:** `architect`

Write a script that reads an inventory file and lists what needs a decision.

**Done when:**

- it works with `sample-inventory.csv` and has tests;
- it finds agents without a current owner, without sign-in, shared widely from the default environment, and without use for 90 days;
- the most urgent agent comes first, and the order is explained;
- it never says "delete". It says who must decide.

**Hints:** the file has 12 agents. Write down your own answer from task 1 first, then compare.

## C15.2 Two flags, one alarm

- **Cost:** `needs-admin`
- **Difficulty:** intermediate
- **Level:** `senior`

Warn the platform team when a new agent is published with a risk.

**Done when:**

- a flow or script reads the real inventory once a day with a documented method;
- it reports only **new** findings;
- the message has the agent, the owner, the reason and the next step;
- it uses the smallest role that works, and you wrote down which.

**Hints:** the inventory page lists the programmatic ways and which of them allow a service principal.

## C15.3 Move to an allow-list

- **Cost:** `needs-admin`
- **Difficulty:** advanced
- **Level:** `senior`

Plan the change from the classic data policy to advanced connector policies for Fernhollow, and test it for one environment group.

**Done when:**

- you list each connector in use, from the inventory, not from memory;
- you show what still needs the classic policy, and why;
- the test ran in mixed mode for a week, with a list of what it blocked;
- you have a way back that takes less than an hour.

**Hints:** custom connectors decide the order.

## C15.4 Two companies, two tenants

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

Fernhollow buys a company with 400 employees, its own tenant and 60 agents. Nobody there knows what a data policy is. Design the first year.

**Done when:**

- the plan says which agents move, which stay, and which end, with a rule instead of a list of names;
- it explains what cannot be moved between tenants with the normal tools, with a source;
- both companies follow the same three zones by a date, and you say what may differ;
- it has numbers for licences and people, with your assumptions;
- it names two things that you decided **not** to do in the first year.

**Hints:** the people matter more than the agents. Find out what they are proud of.
