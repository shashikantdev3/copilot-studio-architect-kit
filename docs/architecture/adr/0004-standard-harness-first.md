# 0004. Build on the standard harness first

- **Status:** Accepted
- **Date:** 2026-12-03
- **Module:** 01, 16

## Context

Since November 2026, Copilot Studio has three runtimes, called "harnesses":

- **Standard harness:** rule-based agents and agent flows.
- **Microsoft Copilot harness:** reasoning-heavy, multi-step work, with skills, memory and a sandbox.
- **Customer Conversation harness:** contact-centre work.

**Status:**

- Most feature docs describe the standard harness.
- Upgrading to the Microsoft Copilot harness is labelled preview. We could not confirm that it is GA (see [research notes, 6.1](../../research-notes.md#61-the-big-change-harnesses)).
- AB-620 and the APL-6006 Applied Skill have moved to the Microsoft Copilot harness.

## Options

1. **Standard harness first.** Documented, stable features; flows and topics behave as written.
2. **Microsoft Copilot harness first.** Matches the newest exams, but features and docs are still moving.

## Decision

Option 1:

- Build the reference solution on the standard harness.
- Teach the harness choice in module 01.
- Offer Microsoft Copilot harness versions as challenges.
- Revisit this ADR when the Microsoft Copilot harness is GA.

## Consequences

- Learners preparing for AB-620 after 18 Dec 2026 must also do the harness challenges.
- A future ADR will record the move, or the reason not to move.
