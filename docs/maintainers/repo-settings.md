# Repo settings to apply by hand (maintainer)

These settings live in GitHub, not in the repo, so apply them yourself. Nothing here was applied automatically.

## Branch protection for `main`

Settings, Rules, Rulesets, New branch ruleset (or Settings, Branches, Add rule):

**Target:**

- [ ] Branch: `main`.

**Pull requests:**

- [ ] Require a pull request before merging.
  - [ ] Required approvals: **1**.
  - [ ] Dismiss stale approvals when new commits are pushed.
  - [ ] Require review from Code Owners.
  - [ ] Require conversation resolution before merging.

**Status checks:**

- [ ] Require status checks to pass. Add these checks (they appear after CI has run once):
  - `Repo checks (labels, secrets, env URLs, style)`
  - `Data files parse (YAML, JSON, XML, CSV)`
  - `Asset API unit tests`
  - `Solutions pack (pac solution pack) (FernhollowCore)`
  - `Solutions pack (pac solution pack) (FernhollowAgents)`
  - `Bicep build`
  - `Markdown lint and links`
  - `Workflow security (zizmor)`
- [ ] Require branches to be up to date before merging.

**History:**

- [ ] Block force pushes.
- [ ] Restrict deletions.
- [ ] Require linear history.

## Merge options

Settings, General, Pull Requests:

- [ ] Allow squash merging only. Turn off merge commits and rebase merging.
- [ ] Default commit message: **Pull request title**.
- [ ] Automatically delete head branches.

## Other settings

- [ ] **Pages:** Settings, Pages, Source: **GitHub Actions**.
- [ ] **Discussions:** turn on. Create the categories Q&A, Show and tell, and Ideas.
- [ ] **Private vulnerability reporting:** Settings, Security.
- [ ] **Dependabot:** alerts and security updates are repo settings. Version updates come from `.github/dependabot.yml` (monthly, one PR for all actions and one for pip, and only versions that are at least 7 days old). Create the `dependencies` label first.
- [ ] **Secret scanning and push protection:** Settings, Security. Push protection stops a key before it reaches GitHub.
- [ ] **Actions, General:** require actions to be pinned to a full-length commit SHA. Our workflows already are.
- [ ] **Actions, Fork pull request workflows:** require approval for first-time contributors.
- [ ] **Environments:** each with yourself as a required reviewer, except `build` and `test`:
  - `proof`: for `proof.yml` (see [verification.md, part B](../verification.md#b-one-time-setup-for-the-proof-workflow-maintainer));
  - `build`, `test`, `production`: for `release.yml` (see [module 14](../../modules/14-alm/README.md)).

## Labels

Create these labels (Issues, Labels). The cost labels match the **Cost:** words used in modules.

| Label | Colour | Use |
| --- | --- | --- |
| `good first issue` | `#7057ff` | Small, well-described, good for a first PR |
| `help wanted` | `#008672` | The maintainer wants help |
| `new-module` | `#1d76db` | A new module or a big new task |
| `docs` | `#0075ca` | Documentation only |
| `bug` | `#d73a4a` | Something does not work |
| `ci` | `#5319e7` | Workflows and checks |
| `dependencies` | `#0366d6` | Dependabot version updates |
| `free-tier` | `#0e8a16` | Needs no licence and no spend beyond free tiers |
| `trial` | `#c2e0c6` | Works on a Copilot Studio or Power Platform trial |
| `payg` | `#fbca04` | Uses pay-as-you-go Azure or Copilot Credits |
| `needs-licence` | `#d93f0b` | Needs a paid licence |
| `needs-admin` | `#b60205` | Needs a Power Platform, Entra or Teams admin |
| `challenge` | `#bfdadc` | A learner-built feature from a CHALLENGES.md |
| `capstone` | `#0b5394` | A capstone submission ([capstone](../capstone.md)) |
| `difficulty: starter` | `#e6f4ea` | |
| `difficulty: intermediate` | `#fff4c2` | |
| `difficulty: advanced` | `#fde0dc` | |
| `level: architect` | `#d4e5ff` | One agent solution ([role levels](../role-levels.md)) |
| `level: senior` | `#a9c8f5` | Several agents, identity, ALM |
| `level: principal` | `#5b8bd9` | A programme across a tenant |
| `fusion` | `#6f42c1` | Touches both this repo and azure-ai-architect-kit |
| `solution-change` | `#c5def5` | Changes unpacked solution source in `src/solutions` |
| `module-00` to `module-16` | `#ededed` | Which module the issue is about |
| `week-1` to `week-13` | `#f9d0c4` | Optional, for cohort programmes |

Shared with the sibling repo:

- `good first issue`, `help wanted`, `new-module`, `docs`;
- the cost labels;
- `challenge`, the difficulty labels, the level labels and the week labels.
