# Module 02 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C02.1 Use SharePoint as the source of truth

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `architect`

Move the HR policies to a SharePoint site you control, and use SharePoint knowledge instead of uploaded files. Then prove that permissions work:

- one test user can read the HR overtime policy, and the agent answers them;
- a user without access does not get the answer.

**Done when:**

- Q01 to Q09 pass with SharePoint citations;
- the permission test is shown with screenshots for both users;
- the PR updates ADR 0003 with what you learned.

**Hints:** [Knowledge in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-copilot-studio). SharePoint knowledge needs end-user sign-in.

## C02.2 Run the test set with agent evaluation

- **Cost:** `trial`
- **Difficulty:** starter
- **Level:** `architect`

Import [eval/test-set.csv](../../eval/test-set.csv) into Copilot Studio's agent evaluation. You will need to convert it to the format it wants. Run it and record the result.

Add a small script `eval/to_copilot_studio.py` that does the conversion, so others can repeat it.

**Done when:**

- a results file in `eval/results/` comes from a real evaluation run;
- the converter script and a note on the exact import format are in the PR;
- [verification.md](../../docs/verification.md) item 20 is updated.

**Hints:** [Agent evaluation](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro).

## C02.3 Vendors from Dataverse

- **Cost:** `needs-licence`
- **Difficulty:** intermediate
- **Level:** `architect`

Create the `Vendor` table in the FernhollowCore solution and load the 14 fictional vendors from [src/data/vendors.csv](../../src/data/vendors.csv). The columns are:

- vendor code;
- category;
- approved yes or no;
- safety-critical items yes or no.

Add it as Dataverse knowledge, so the agent can answer "Is vendor V-014 approved for fall-protection harnesses?" The vendors have codes such as V-001, not names, so nobody mistakes them for real organizations.

**Done when:**

- the table is in `src/solutions/FernhollowCore` as unpacked source;
- the 14 rows from `src/data/vendors.csv` are loaded;
- 3 new eval questions pass.

**Hints:** [Add existing knowledge sources](https://learn.microsoft.com/en-us/microsoft-copilot-studio/knowledge-add-existing-copilot). Module 05 builds on this table.

## C02.4 A retrieval experiment

- **Cost:** `trial`
- **Difficulty:** advanced
- **Level:** `senior`

Pick one way of writing the knowledge files that might affect retrieval quality:

- one big combined file vs the seven files;
- with vs without `##` headings;
- tables vs prose.

Run the same policy questions (tag `policy`) on both versions and compare the scores.

**Done when:**

- a results table shows both runs, with the same questions and the same model;
- the PR adds a "Writing knowledge for retrieval" section to this module's README, with your findings and their limits (sample size, one run).

**Hints:** keep everything else the same; record the date and model.

## C02.5 A knowledge freshness process

- **Cost:** `free-tier`
- **Difficulty:** starter
- **Level:** `senior`

Design how Fernhollow keeps knowledge correct:

- who owns each source;
- how often it is reviewed;
- what happens when a policy changes;
- how the eval set is updated.

Put it in [docs/architecture/governance.md](../../docs/architecture/governance.md) as a new section. Then add an "owner" and "review by" line to each file in `src/knowledge/`.

**Done when:**

- the process fits on one page;
- every knowledge file has an owner and review date;
- the process says what the agent should do when a document is past its review date.

**Hints:** look at ADR 0003 and the threat model risks.
