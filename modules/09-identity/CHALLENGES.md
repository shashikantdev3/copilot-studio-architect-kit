# Module 09 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C09.1 The asset API knows the user

- **Cost:** `free-tier` `needs-admin`
- **Difficulty:** advanced
- **Level:** `senior`

Replace the shared key of the asset API with Microsoft Entra ID, so the API itself decides whose devices it returns.

**Done when:**

- "list my devices" takes the user from the token, and the `owner` input is gone;
- GetAsset returns a device only to its owner or to the IT service desk, and says nothing about others;
- a call without a token, with a token for another API, and with a changed token are refused, each shown by a test;
- the API refuses all calls when the platform's own sign-in check is off;
- the threat model rows about the function key, owner lookup and device lookup are updated.

**Hints:** let App Service authentication check the token. Do not write your own check. The connector needs the on-behalf-of setting.

## C09.2 A list of every identity in the solution

- **Cost:** `trial`
- **Difficulty:** starter
- **Level:** `architect`

List every identity that Fernhollow Help touches: users, the agent, connections, keys, flows and the pipeline.

**Done when:**

- each row has an owner, its rights, where the secret is kept, when it expires and what breaks when it stops;
- at least one identity has more rights than it needs, and you propose the fix;
- no real address, ID or key is in the file.

**Hints:** start from the connection references in the solution, then the Azure resources in `infra/`.

## C09.3 The maker leaves the company

- **Cost:** `needs-licence` `needs-admin`
- **Difficulty:** intermediate
- **Level:** `senior`

The person who built Fernhollow Help leaves on Friday. Their account is disabled at 17:00.

**Done when:**

- you predicted in writing what stops working, then tested it in a learning environment with a disabled test maker;
- a runbook of one page moves ownership and connections before Friday;
- a design change makes the next departure boring, for example a service identity for shared connections;
- your notes show where the prediction was wrong.

**Hints:** look at connections, flows, agent ownership and the sponsor of the agent identity.

## C09.4 Identity rules for a hundred agents

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

Write the identity standard that every new agent must follow.

**Done when:**

- it fits on two pages and a maker can check their agent in ten minutes;
- it covers sign-in per channel, credentials per tool type, secrets, guests, leavers and review dates;
- each rule names the setting that enforces it, or says honestly that only a review can;
- two example agents are checked against it, and one of them fails.

**Hints:** a rule without an owner or a control is a wish.
