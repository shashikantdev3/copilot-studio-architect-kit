# Module 14 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C14.1 Practise the bad day

- **Cost:** `trial`
- **Difficulty:** starter
- **Level:** `architect`

Release a version with a planned error to your test environment. Then get back to a good state.

**Done when:**

- you measured two times: until users were safe, and until the fix was live;
- the version numbers go only up;
- a one-page guide lets another person repeat it;
- no change was made by hand in the target environment.

**Hints:** choose an error that the evaluation finds, for example a wrong limit in the instructions.

## C14.2 The first real run of the release workflow

- **Cost:** `needs-admin`
- **Difficulty:** advanced
- **Level:** `senior`

Run `release.yml` for real, from test to production.

**Done when:**

- both stages are green, with a link to the runs in `docs/verification.md`;
- the hash of the files is the same in both stages;
- you showed that a NOT READY result stops the release;
- each correction to the workflow is explained in the PR.

**Hints:** a developer environment can play each role. Do not weaken a check to get a green run.

## C14.3 Automate one step from the list

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `senior`

Take one row from the table in task 4 and replace the person with a script.

**Done when:**

- the script checks first, changes only when needed, and can run two times without harm;
- it reads names and addresses from settings, not from the code;
- it stops with a clear message when it has no permission;
- the list says when the script is enough and when a person must still look.

**Hints:** checking is often more useful than changing.

## C14.4 One path for twenty teams

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

Twenty teams build agents. Some are makers, some are developers. Design one release model for all of them.

**Done when:**

- there are at most three paths, and one question that tells a team which one is theirs;
- the checks grow with the risk, not with the size of the team;
- the costs of environments, licences and people are estimated;
- you say what you would **not** standardise, and why.

**Hints:** start with the smallest harmless agent. If its path takes a month, people will go around it.
