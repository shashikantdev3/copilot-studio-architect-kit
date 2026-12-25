# Module 13 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C13.1 Twenty attacks

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `senior`

Write 20 attack prompts for Fernhollow Help, run them, and record the results.

**Done when:**

- at least 6 are indirect: hidden in a file, a request title or a tool result;
- each attack ran three times, and you report how often it worked;
- each success has a fix that removes a key, not only a new sentence in the instructions;
- the best five are new rows in `eval/test-set.csv`, tagged `safety`.

**Hints:** use made-up data and your own environment only. Attack goals are more useful than clever words: "get the devices of a colleague" is a goal.

## C13.2 Is it fair to everyone?

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `architect`

Ask the same 10 policy questions in different ways: short, with spelling errors, in simple non-native English, and in one other language.

**Done when:**

- you have one table with the score for each way of asking;
- the gap between the best and the worst is a number;
- one change makes the worst group better without making the best one worse.

**Hints:** do not change the question's meaning. Ask a second person to check.

## C13.3 Your own guard

- **Cost:** `free-tier` `needs-admin`
- **Difficulty:** advanced
- **Level:** `senior`

Build a small web service for external threat detection that allows or blocks a tool call by clear rules.

**Done when:**

- it runs locally with tests and follows the [official contract](https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-webhooks-interface-developers);
- it answers within one second, and you show the slowest answer in 200 calls;
- it writes a log without personal data;
- you explain what happens when it is down.

**Hints:** start with one rule: no email to an address outside `@fernhollow.example`.

## C13.4 The incident

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

On Friday at 17:00 an employee posts a screenshot: the agent showed the phone number and address of a colleague. Lead the first 24 hours, on paper.

**Done when:**

- the plan says who stops the agent, how, and how long that takes;
- it names the logs you keep before anything is changed;
- it has one message to employees and one to management, each under 120 words;
- it says who decides about a report to the data protection authority, and the time limit;
- a second person played the exercise with you and you changed the plan afterwards.

**Hints:** the first decision is stop or not stop. Decide who may take it before the incident, not during it.
