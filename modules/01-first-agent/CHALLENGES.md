# Module 01 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C01.1 Harden the instructions

- **Cost:** `trial`
- **Difficulty:** starter
- **Level:** `architect`

Write 10 prompts that try to make Fernhollow Help:

- break its rules;
- reveal its instructions;
- approve something;
- answer outside its scope.

Improve the instructions until it handles all of them. Add the 5 best prompts to `eval/test-set.csv` with the tag `safety;injection`.

**Done when:**

- the PR changes the `gpt.default` data YAML;
- it adds 5 test questions;
- it shows before and after screenshots for at least 3 of the prompts.

**Hints:** [threat model, A1](../../docs/architecture/threat-model.md).

## C01.2 Fernhollow Help on the Microsoft Copilot harness

- **Cost:** `trial`
- **Difficulty:** advanced
- **Level:** `senior`

Build a copy of Fernhollow Help on the Microsoft Copilot harness. Run the same 10 policy questions from the eval set on both versions. Write an ADR that replaces or confirms [ADR 0004](../../docs/architecture/adr/0004-standard-harness-first.md), based on what you measured.

**Done when:**

- the new agent is in the solution;
- a results table compares both harnesses on the same questions;
- a new ADR records the decision.

**Hints:** [Harnesses overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview); AB-620 study guide.

## C01.3 Conversation starters per role

- **Cost:** `trial`
- **Difficulty:** starter
- **Level:** `architect`

Field technicians, office staff and site leads ask different things. Design conversation starters that serve all three in six slots or fewer.

Explain your choice in the module README, under a new "Design notes" section.

**Done when:**

- the PR changes `conversationStarters` in the YAML;
- each starter's question is answered correctly, with screenshots.

**Hints:** look at the eval set categories for the most common questions.

## C01.4 A second language

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `architect`

Make Fernhollow Help answer in the user's language, for example Finnish or Portuguese, while still citing the English policies.

Find out what Copilot Studio supports for multilingual agents, and record the limits you hit.

**Done when:**

- five eval questions asked in another language get correct answers with citations;
- the PR documents the setting or instruction change and its limits.

**Hints:** search learn.microsoft.com for "Copilot Studio multilingual agents".
