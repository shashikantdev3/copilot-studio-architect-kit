# Security policy

## What to report

- a secret, key, token, password or environment URL committed to the repo
- a script or template that grants more access than it says it does
- a flaw in the reference solution's design that would be unsafe if copied into production

## How to report

Please do **not** open a public issue for a security problem. Use GitHub's **private vulnerability reporting** (Security tab, then "Report a vulnerability"). If that is not available, contact the maintainer through the GitHub profile.

You should get a reply within 7 days.

## If you committed a secret

1. **Revoke the secret first:** rotate the key, delete the app secret or reset the password.
2. **Then** remove it from the repo history. Deleting the line is not enough, because it stays in the history.

## How we keep the download safe

No repo is 100% safe. This is what we check, how, and what we do not check.

| Risk | What we do | Checked |
| --- | --- | --- |
| A secret in the repo | `scripts/check_repo.py` in CI looks for keys and environment URLs. Before each large change we also search the whole Git history | 2026-12-25: 9 commits, 261 stored files, nothing found |
| A bad Python package | Exact versions with hashes (`--require-hashes`), and no builds from source in CI | 2026-12-25: 0 known vulnerabilities in the [OSV database](https://osv.dev) for all locked packages |
| A changed GitHub Action | Each action is pinned to a commit, not to a tag | zizmor in CI |
| A changed program file | CI checks the SHA-256 hash of Bicep and lychee before it runs them | Each CI run |
| A brand new malicious release | Dependabot waits 7 days before it proposes a version. Security fixes do not wait | `.github/dependabot.yml` |
| A mistake in a workflow | [zizmor](https://docs.zizmor.sh) reads all workflows. No workflow may change the repo. The docs site may publish pages, and the proof and release workflows may ask for a short sign-in token | Each CI run |

**Not checked by a hash:**

- `pac` and `azd` in the workflows. The version is fixed, and they come from Microsoft's own sources over HTTPS.
- The tools you install yourself in module 00 (`winget`, `dotnet tool`).

**Before you run a script from any repo, this one too:** open it and read it. Ours are short, and each one says at the top what it changes.

Based on Astral's [advice on supply chain attacks](https://astral.sh/blog/securing-from-supply-chain-attacks).

## Scope

This is a training repo. The reference solution shows good practice, but it is not a supported product. Review it before you use any part of it in production.
