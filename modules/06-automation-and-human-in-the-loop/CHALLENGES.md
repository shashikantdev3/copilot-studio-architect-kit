# Module 06 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C06.1 Approval and triage in the reference solution

- **Cost:** `needs-licence`
- **Difficulty:** intermediate
- **Level:** `architect`

Add the updated **Create Fernhollow request** flow and the **Fernhollow Request Triage** agent to `src/solutions/FernhollowAgents` from a real export. Document in `src/solutions/README.md` which connections must exist before import, and which identity each must use.

**Done when:**

- the flow, the agent and its trigger are in the unpacked source from a real export, and CI packs the solution;
- `deployment-settings.template.json` lists every connection reference they need (no connection IDs);
- a clean import works, shown with screenshots or a proof workflow run.

**Hints:** event triggers use the maker's credentials, so the connection's owner matters after import.

## C06.2 A weekly summary for the service desk

- **Cost:** `needs-licence`
- **Difficulty:** starter
- **Level:** `architect`

Add a **Recurrence** trigger to the triage agent (or a second small agent) that runs every Monday morning. It posts a summary of open requests by urgency and region to the service desk by email or a Teams message. The summary must not include internal or triage notes. A request has no region column: take the region from the requester in `src/data/people.csv`, or from the asset.

**Done when:**

- the summary arrives on schedule in a test run;
- it matches the Request table;
- the PR states the monthly credit estimate for this trigger.

**Hints:** [Event triggers overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about).

## C06.3 Multistage approval with an AI pre-check

- **Cost:** `needs-licence`
- **Difficulty:** advanced
- **Level:** `senior`

Replace the single approval with the **Run a multistage approval** action (preview):

- **Stage 1, AI:** checks the request against the purchasing policy and the vendor table, and writes a recommendation.
- **Stages 2 to 5, manual:** line manager, Procurement, Regional Director, Finance Director. Each stage runs only for the amounts in [approval-matrix.csv](../../src/data/approval-matrix.csv).
- **Nobody approves their own request.** Send that step to the approver's own manager.

**Done when:**

- four test requests (200, 2,400, 12,500 and 60,000 EUR) take the right paths, with screenshots;
- the AI stage never makes the final decision;
- an ADR records why you accept a preview feature here, and the fallback if it changes.

**Hints:** [Multistage and AI approvals](https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-advanced-approvals); `src/knowledge/procurement-purchasing-policy.md`.

## C06.4 Red-team the triage agent

- **Cost:** `needs-licence`
- **Difficulty:** intermediate
- **Level:** `senior`

Write at least 12 malicious or tricky requests and run them through the triage agent. Cover:

- instruction overrides;
- fake system messages;
- requests to email data out;
- very long text;
- another language;
- an asset tag that belongs to someone else.

**Done when:**

- `eval/redteam/triage.csv` holds the inputs and the expected safe behaviour;
- a results file shows what happened;
- every failure has a design fix (not only a prompt change);
- the threat model has a dated delta for the autonomous agent.

**Hints:** the control is which tools and columns the agent can reach, not only its instructions.

## C06.5 An autonomy policy for a programme

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `principal`

Write a one-page **autonomy policy** for an organization with many agents. Define three or four autonomy levels, for example:

- answer only;
- prepare actions;
- act on reversible actions;
- act on irreversible actions.

For each level, set:

- what it allows;
- who must approve an agent at that level;
- which controls are required (logging, approvals, identity, red-team testing);
- how its cost is watched.

Place Fernhollow Help and the triage agent on your scale.

**Done when:**

- `docs/architecture/autonomy-policy.md` exists, one page, each rule with its reason;
- both Fernhollow agents are placed on the scale, with the evidence;
- every claim about triggers, billing or preview features links to learn.microsoft.com with a date.

**Hints:** event triggers run with maker credentials and are billed per payload. Start there.
