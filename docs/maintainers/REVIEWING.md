# Reviewing pull requests (maintainer guide)

How to review learners' PRs: consistently, kindly, and like a real architecture review. The goal is that every merged PR is work the learner can defend in an interview.

## 1. Before you read the code

- [ ] **CI is green:**
  - repo checks;
  - data files;
  - unit tests;
  - solution pack;
  - Bicep;
  - Markdown and links.
  If not, reply with the failing job name and wait.
- [ ] **The PR does one thing** (one challenge, one fix). If not, ask to split it.
- [ ] **The linked issue exists** (for challenges: the Claim a challenge issue).

## 2. Checklist

| # | Check | How to check | Blocking? |
| --- | --- | --- | --- |
| 1 | Cost and licence label present for the work, and for any new task or challenge | PR description; `**Cost:**` lines (CI checks modules) | Yes |
| 2 | No secrets, keys, tokens, tenant IDs, environment URLs, connection IDs | CI check, plus read every changed JSON and YAML file | Yes |
| 3 | No real organization, customer or people names; no internal documents; no personal data | Read the diff | Yes |
| 4 | Environment variables and connection references used, nothing hard-coded | Search the diff for `http`, `@`, numbers in flows and topics | Yes |
| 5 | Tools use end-user credentials, or maker credentials are justified | Tool settings in the YAML; PR text | Yes |
| 6 | Solution diff is readable: unpacked source, no `.zip`, no unrelated noise (version, icon, `synchronizationstatus`) | Files changed tab | Yes |
| 7 | Publisher prefix stays `fhw` | Schema names in the diff | Yes |
| 8 | Evidence attached (screenshots, eval run, smoke test output) matching the challenge's "done when" | PR description | Yes |
| 9 | Test questions added to `eval/test-set.csv` for new capability | Diff | Usually |
| 10 | Docs updated: module README or CHALLENGES, diagram, ADR for a design choice, threat model for new tools or connectors | Diff | Usually |
| 11 | Descriptions on topics, tools and agents are clear and specific | Read them as the planner would | Suggestion unless harmful |
| 12 | Plain English, no em dashes, new terms in the glossary | Read the Markdown | Suggestion |

**Check the riskiest part yourself:**

- If the PR adds a connector, an MCP server or an autonomous trigger, import the PR's solution into your own environment and try it.
- Record that in [verification.md](../verification.md) if it proves something new.

## 3. Giving feedback

**Prefix every comment:**

| Prefix | Meaning |
| --- | --- |
| **must fix** | Blocks the merge. Say why, and what "fixed" looks like. |
| **suggestion** | A better way. The author decides. |
| **nit** | A tiny style point. Never blocks. |
| **question** | You want to understand. Not a request to change. |
| **praise** | Name what is good, specifically. At least one per review. |

**How to write comments:**

- **Be kind and specific.** "This tool uses maker credentials, so any user gets your Dataverse access. Switch to end-user, or explain in the PR why it is safe" is better than "security issue".
- **Review the work, not the person.** Ask "what happens if..." questions that an interviewer would ask.
- **Approve or request changes.** Do not leave a PR with only comments for more than a few days.
- **Summarise.** When you request changes, end with a short list of the **must fix** items.

## 4. Merge rules

- **Squash merge only.**
- **Title:** the squash title follows conventional commits, with the challenge ID when there is one:
  - `feat(02): use SharePoint as knowledge (C02.1)`
  - `fix(setup): handle device-code sign-in`
  - `docs(glossary): explain MCP`
  - Types: `feat`, `fix`, `docs`, `refactor`, `test`, `ci`, `chore`.
- **Co-author:** keep the contributor as co-author (GitHub does this when squashing their commits).
- **Version bump:** after merging solution changes, bump the version in `Other/Solution.xml` of the changed solution in a follow-up `chore` commit, if the PR did not.
- **Close the loop:**
  - close the Claim a challenge issue;
  - add the contributor to the challenge's "Done by" list in [docs/challenges.md](../challenges.md).

## 5. When to say no

Close the PR, kindly and with a reason, when it:

- adds a dependency on a paid service without a cost label and a free or trial alternative;
- copies content from another repo or course;
- contains internal material from a real organization, even after a request to remove it. Also ask the author to rotate anything secret.
