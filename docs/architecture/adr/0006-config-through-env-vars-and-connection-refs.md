# 0006. All configuration through environment variables and connection references

- **Status:** Accepted
- **Date:** 2026-12-03
- **Module:** 00, 04, 14

## Context

The same solution must import into many learners' environments, and later into test and production. URLs, limits and connections are different in each.

## Options

1. **Hard-code values in flows and topics.** Fast, but breaks on every import and leaks environment details into Git.
2. **Environment variables** for values, plus **connection references** for connections. Set at import time with a deployment settings file.

## Decision

Option 2. **Rules:**

- No URL, ID, limit or email address is hard-coded in `src/`.
- Every value lives in an environment variable with the `fhw_` prefix and a safe default.
- Every connector use goes through a connection reference.
- `deployment-settings.template.json` is committed. The filled-in `deployment-settings.json` is git-ignored.

## Consequences

- CI fails a pull request if `src/solutions` contains an environment URL (`*.dynamics.com`) or anything that looks like a secret.
- Connections still have to be created in each environment, often by a person in the UI. The setup script lists them.
