# Contributing

Thank you for helping. This repo grows through learners' pull requests: challenges, fixes, new tasks and docs. This guide shows you how to send a pull request (PR) that gets merged quickly.

By contributing you agree to the [code of conduct](CODE_OF_CONDUCT.md) and to license your work under the [MIT licence](LICENSE).

## Ground rules

- **No real organizations:**
  - Never include the name, customers, people or internal documents of any real organization.
  - Never use real organization names in examples.
  - Use the fictional Fernhollow Wind Services.
- **No secrets and no environment details:**
  - No keys, passwords, tokens, tenant IDs, environment URLs or connection IDs.
  - CI checks for these, but you are responsible.
- **One challenge or one fix per PR.** Small PRs get reviewed fast.
- **Plain, simple English:**
  - Short sentences.
  - Explain every new term, or add it to the [glossary](docs/glossary.md).
  - No em dashes.

## 1. Pick something to do

- **A challenge:**
  - Every module ends with a `CHALLENGES.md`. Pick one and open a **Claim a challenge** issue.
  - Several people can do the same challenge. Claiming just tells others you are on it.
  - Each challenge has a **Cost**, a **Difficulty** and a **Level** (`architect`, `senior` or `principal`). Level says what kind of decision it trains; see [role levels](docs/role-levels.md).
- **A fix or improvement:** open a **Bug** or **Improvement** issue first, unless it is a typo.
- **A new task or module:** open a **New task or module** issue and agree the scope first.

## 2. Fork and branch

1. Fork the repo on GitHub.
2. Clone your fork.
3. Create a branch:

```powershell
git clone https://github.com/<you>/copilot-studio-architect-kit.git
cd copilot-studio-architect-kit
git switch -c challenge/C02.1-sharepoint-knowledge
```

Branch names:

| Type | Pattern | Example |
| --- | --- | --- |
| Challenge | `challenge/<ID>-<short-name>` | `challenge/C02.1-sharepoint-knowledge` |
| Fix | `fix/<short-name>` | `fix/setup-script-device-code` |
| Docs | `docs/<short-name>` | `docs/glossary-mcp` |
| New task or module | `feat/<module>-<short-name>` | `feat/07-mcp-module` |

## 3. Set up your environment

Follow [module 00](modules/00-setup/README.md): import the solutions into **your own** managed developer environment or sandbox with `scripts/setup.ps1` or `scripts/setup.sh`.

## 4. Build your change

**Work in the FernhollowAgents (or FernhollowCore) solution:**

- In Copilot Studio, open **Solutions** and create or edit components **inside the solution**. Components created outside it will not be exported.

**Follow the reference design rules:**

- **No hard-coded values:**
  - No URL, limit, email or ID hard-coded in a topic or flow.
  - Use an environment variable with the `fhw_` prefix.
  - Add it to `src/solutions/deployment-settings.template.json` ([ADR 0006](docs/architecture/adr/0006-config-through-env-vars-and-connection-refs.md)).
- **Connection references:**
  - Every connector goes through a connection reference.
  - Tools use **end-user** credentials unless you explain in the PR why maker credentials are safe.
- **Descriptions matter:**
  - Write a clear description on every topic, tool and agent.
  - Generative orchestration chooses by description ([ADR 0001](docs/architecture/adr/0001-generative-orchestration-with-few-topics.md)).

## 5. Export your work as readable source

**Unpacked source only:**

- Reviewers read your solution as unpacked source, not as a `.zip`.
- `.zip` files are git-ignored. Never commit one.

```powershell
# 1. In Copilot Studio: open the solution and run "Add required objects" on your agent.
# 2. Export the unmanaged solution and unpack it over the source folder:
pac solution export --name FernhollowAgents --path out/FernhollowAgents.zip --overwrite
pac solution unpack --zipfile out/FernhollowAgents.zip --folder src/solutions/FernhollowAgents --packagetype Unmanaged --allowDelete
# 3. Check the diff:
git status
git diff --stat
```

**Clean the diff before you commit:**

- **Keep** the files your change touched:
  - new or changed `botcomponents/.../data` YAML;
  - flows under `Workflows/`;
  - environment variables.
- **Revert** noise you did not mean to change:
  - `Version` in `Other/Solution.xml` (the maintainer bumps versions);
  - a new `synchronizationstatus` element in `bot.xml`;
  - icon changes. To revert a file: `git checkout -- <file>`.
- **Never** commit `deployment-settings.json` (your real values) or anything under `out/`.

If you changed **FernhollowCore** (for example, a new environment variable), export and unpack it the same way into `src/solutions/FernhollowCore`.

## 6. Run the local checks

```powershell
python -m pip install --require-hashes -r scripts/requirements-ci.txt   # once, best in a virtual environment
python scripts/check_repo.py                        # cost labels, secrets, env URLs, style
python -m pytest -q src/azure/asset_api/tests       # if you touched the Azure Function
pac solution pack --zipfile out/test.zip --folder src/solutions/FernhollowAgents --packagetype Unmanaged
```

If you do not have `pac` locally, CI packs the solutions for you on the PR.

## 7. Show it works (evidence)

Every PR that changes the agent needs evidence. Attach at least one of these to the PR:

- screenshots of the test pane answering the challenge's "done when" questions;
- an evaluation run recorded with [eval/results/run-template.md](eval/results/run-template.md);
- for Azure changes: the output of the smoke test or `azd up`.

**Add test questions:** if you added a capability, add at least one question to [eval/test-set.csv](eval/test-set.csv).

## 8. Open the pull request

**PR title:** use a [conventional commit](https://www.conventionalcommits.org/) style. This title becomes the squashed commit message.

| Change | Title |
| --- | --- |
| Challenge | `feat(02): use SharePoint as knowledge (C02.1)` |
| Fix | `fix(setup): handle device-code sign-in` |
| Docs | `docs(glossary): explain MCP` |

**PR template:** fill in the template. Unticked boxes are fine if you explain why.

## What a good PR looks like

- **Scope:** one challenge, one clear purpose.
- **Cost label:**
  - the challenge's cost label is in the PR;
  - any new task or challenge you add has a **Cost:** line.
- **Clean source:** a small, readable solution diff, with no zip files and no noise.
- **No hard-coding:** no secrets and no environment details; environment variables and connection references used.
- **Evidence:** attached, and test questions added.
- **Docs updated:**
  - module README or CHALLENGES;
  - diagram if the architecture changed;
  - ADR if you made a design decision ([template](docs/architecture/adr/template.md));
  - threat model if you added a tool, connector or MCP server.

## How reviews work

**The review:**

- The maintainer reviews with [docs/maintainers/REVIEWING.md](docs/maintainers/REVIEWING.md), so you can read the checklist in advance.
- Expect questions like in a real design review: why this option, what it costs, what could go wrong.
- Comments marked **must fix** block the merge.
- **Suggestion** and **nit** comments are optional.

**Merging:** PRs are squash-merged. Your PR title becomes the commit on `main`, with you as co-author.

## Adding a challenge or task

See [docs/maintainers/add-a-challenge.md](docs/maintainers/add-a-challenge.md): it takes about 15 minutes.
