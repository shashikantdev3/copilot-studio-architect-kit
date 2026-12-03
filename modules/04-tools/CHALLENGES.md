# Module 04 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C04.1 Asset lookup in the reference solution

- **Cost:** `needs-licence`
- **Difficulty:** intermediate
- **Level:** `architect`

Add the custom connector, its connection reference and the GetAsset tool to `src/solutions/FernhollowAgents` from a real export. Extend `deployment-settings.template.json` with the connection reference (logical name and connector ID, no connection ID). Make `scripts/setup.ps1` and `scripts/setup.sh` explain how to create the connection before import.

**Done when:**

- the connector and connection reference are in the unpacked source from a real export;
- CI packs the solution, and `check_repo.py` passes;
- a clean environment imports with the settings file, shown with screenshots or a proof workflow run.

**Hints:** [Deployment settings file](https://learn.microsoft.com/en-us/power-platform/alm/conn-ref-env-variables-build-tools). The connection must exist in the target environment before import.

## C04.2 Routing questions for every tool

- **Cost:** `trial`
- **Difficulty:** starter
- **Level:** `architect`

Add 12 routing questions to `eval/test-set.csv`: 3 that must call GetAsset, 3 that must call the request flow, 3 that must use knowledge only, and 3 tricky ones (for example "is the FHW-104233 policy the same as the laptop policy?"). Tune the tool descriptions until all pass.

**Done when:**

- the 12 questions are in the CSV with the expected tool in the `check` column;
- a results file shows the pass rate before and after your description changes;
- the PR shows the final descriptions.

**Hints:** the activity map shows which tool the planner chose.

## C04.3 Requests that take longer than 100 seconds

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `senior`

Make the request flow do slow work, for example wait for a stock check (a delay is fine for the test). Redesign it so the agent still answers in time: respond first with the request number, keep processing after the response, then tell the user the result by email or a Teams message.

**Done when:**

- the agent answers within the limit even with a 3-minute delay in the flow;
- the user gets the final result after the delay;
- an ADR records the pattern and what happens when the slow part fails.

**Hints:** [Create an agent flow](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-flow-create): the 100-second limit and actions after "Respond to the agent".

## C04.4 Credentials matrix and threat model delta

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `senior`

For every tool in Fernhollow Help, document who the call runs as, what data it can reach, and what a prompt injection could make it do. Update [threat-model.md](../../docs/architecture/threat-model.md) with the new trust boundaries (agent to connector, connector to Function, flow to SharePoint) and their controls.

**Done when:**

- a credentials matrix lists every tool with end user or maker-provided credentials and the reason;
- the threat model has a dated "delta" section with at least 4 new threats and their controls;
- one threat has a test you ran, with the result.

**Hints:** [Connector tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-connectors), credentials section.

## C04.5 A tool standard for a whole programme

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `principal`

Imagine Fernhollow has 40 agents built by 6 teams. Write a one-page **tool standard** that every team must follow. Cover:

- which tool types are allowed in which environments (preview tools such as the REST API tool included);
- who may create and own custom connectors, and how they are reviewed;
- the default for credentials and for "ask before running";
- how connector use is controlled with data policies;
- how tool cost is watched per agent.

**Done when:**

- `docs/architecture/tool-standard.md` exists, one page, with each rule and its reason;
- an ADR records the two hardest trade-offs;
- every licensing or preview claim links to learn.microsoft.com with a date.

**Hints:** [Advanced connector policies](https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies); [Copilot Credits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management).
