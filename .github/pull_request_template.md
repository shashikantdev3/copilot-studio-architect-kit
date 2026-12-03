## What this PR does

<!-- One or two sentences. Link the issue: "Closes #123". For a challenge, give its ID, for example C02.1. -->

## Cost and licence

<!-- Which labels apply to running this change: free-tier, trial, payg, needs-licence, needs-admin -->

## Evidence

<!-- Screenshots of the test pane, an eval run (eval/results/...), or smoke test output. Show the challenge's "done when". -->

## Checklist

- [ ] One challenge or one fix only
- [ ] Cost and licence label stated above, and every new task or challenge has a **Cost:** line
- [ ] No secrets, keys, tokens, tenant IDs, environment URLs or connection IDs
- [ ] No real organization, customer or people names, no internal documents, and no personal data
- [ ] Values come from environment variables (`fhw_` prefix) and connections from connection references; nothing hard-coded
- [ ] Tools use end-user credentials, or I explain below why maker credentials are safe
- [ ] Solution changes are unpacked source (no `.zip`), and I removed unrelated noise (version, icon, `synchronizationstatus`)
- [ ] Test questions added to `eval/test-set.csv` for new capability
- [ ] Docs updated: module README or CHALLENGES, diagram, ADR for design choices, threat model for new tools or connectors
- [ ] `python scripts/check_repo.py` passes locally
- [ ] If I changed Azure parts: `azd up` and `azd down --force --purge` tested, or I say here why not

## Notes for the reviewer

<!-- Anything you are unsure about, trade-offs you made, or what you could not test. -->
