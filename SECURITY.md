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

## Scope

This is a training repo. The reference solution shows good practice, but it is not a supported product. Review it before you use any part of it in production.
