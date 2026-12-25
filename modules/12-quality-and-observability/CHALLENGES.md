# Module 12 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C12.1 The first recorded run

- **Cost:** `needs-licence`
- **Difficulty:** starter
- **Level:** `architect`

No evaluation result is recorded in this repo yet. Make the first one.

**Done when:**

- a file in `eval/results/` follows the template and names the commit;
- the exact column names of the export are in your notes, and `eval_report.py` reads the file without extra options;
- every failure has a cause from the table in task 3;
- no real name or tenant detail is in the files.

**Hints:** a NOT READY result is welcome. An honest first number is worth more than a good one.

## C12.2 Is the judge fair?

- **Cost:** `needs-licence`
- **Difficulty:** intermediate
- **Level:** `senior`

Check the **Meaning match** and **Custom** judges against people.

**Done when:**

- two people score 40 answers without seeing the judge's result;
- you report how often the people agree with each other, and with the judge;
- you find the pass score that agrees best with the people;
- you name one kind of answer where the judge is not reliable.

**Hints:** if two people do not agree, the question or the expected answer is unclear.

## C12.3 An alert that somebody reads

- **Cost:** `free-tier` `needs-licence`
- **Difficulty:** intermediate
- **Level:** `senior`

Design at most three alerts for Fernhollow Help and build one.

**Done when:**

- each alert has a limit, a receiver and a first action;
- the built one fires in a test and stays quiet on a normal day;
- it is deployed as code in `infra/`;
- it contains no message text and no names.

**Hints:** start from "who must get up, and to do what?".

## C12.4 Prove the value

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

The finance director asks after three months: "Was it worth it?". Design the measurement now, before go-live.

**Done when:**

- the state before the agent is measured or honestly estimated;
- time saved is not counted twice, and the cost of wrong answers is included;
- the plan names the number at which Fernhollow should stop the project;
- the answer to the director fits on one page.

**Hints:** a session is not a saved phone call. Find a way to check.
