# Module 00 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C00.1 A "doctor" script

- **Cost:** `free-tier`
- **Difficulty:** starter
- **Level:** `architect`

Write `scripts/doctor.ps1` and `scripts/doctor.sh`. They check everything a learner needs before setup:

- `pac`, `azd` and Python are installed, with their versions;
- whether `pac auth list` has a profile;
- whether `azd auth login --check-status` passes.

They print a clear next step for each missing item.

**Done when:**

- both scripts run on a machine with nothing installed and on a ready machine, and print the right advice;
- screenshots of both runs are in the PR.

**Hints:** [pac auth](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/auth).

## C00.2 Dev container for Codespaces

- **Cost:** `free-tier`
- **Difficulty:** intermediate
- **Level:** `architect`

Add a `.devcontainer/` that installs the .NET SDK, `pac`, `azd`, Python 3.11 and Node. Then a learner can run module 00 from GitHub Codespaces with device-code sign-in.

**Done when:**

- `pac help`, `azd version` and `python scripts/check_repo.py` work in a fresh Codespace;
- `setup.sh --device-code` reaches the sign-in prompt;
- the PR shows the output.

**Hints:** device code is added automatically in Codespaces ([pac auth](https://learn.microsoft.com/en-us/power-platform/developer/cli/reference/auth)).

## C00.3 Setup with a service principal

- **Cost:** `needs-admin`
- **Difficulty:** advanced
- **Level:** `senior`

Extend both setup scripts with an option to sign in as a service principal (application user), so the import can run unattended.

The secret must come from an environment variable or federated sign-in, never a parameter written in a file.

**Done when:**

- the import runs without a browser;
- the PR documents the admin steps (app registration, application user, role);
- no secret appears in the repo or in the script output.

**Hints:** `pac auth create --applicationId --clientSecret --tenant`, or `--githubFederated`; `pac admin assign-user --application-user`.

## C00.4 Licence and environment plan for your own team

- **Cost:** `free-tier`
- **Difficulty:** starter
- **Level:** `senior`

Write `docs/plans/<your-handle>-team-plan.md` for a made-up team of 8 makers and 300 users. Include:

- which environments;
- which licences;
- who does each admin step;
- the monthly cost estimate with assumptions, using [cost-model.md](../../docs/architecture/cost-model.md) as the pattern.

No real organization names.

**Done when:**

- every number has a source link or is marked as an assumption;
- the plan names which steps need an admin.

**Hints:** [research notes, sections 2 to 4](../../docs/research-notes.md).

## C00.5 Make setup safe to run twice

- **Cost:** `trial`
- **Difficulty:** intermediate
- **Level:** `architect`

Running setup a second time should upgrade the solutions cleanly and skip steps that are already done. Add a `-WhatIf` (PowerShell) and `--dry-run` (bash) mode that prints what would happen without changing anything.

**Done when:**

- the PR shows two runs in a row, both succeeding;
- it shows one dry run that changes nothing;
- the module 00 README explains the new options.

**Hints:** `pac solution import --stage-and-upgrade`, `pac solution list`.
