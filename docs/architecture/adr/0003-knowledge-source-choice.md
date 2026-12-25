# 0003. Knowledge: files first, then SharePoint, then Azure AI Search

- **Status:** Accepted
- **Date:** 2026-12-03
- **Module:** 02, 11

## Context

The agent answers from about seven policy documents today. More will come later, including large technical manuals.

**Constraints:**

- the course must work for learners who have no SharePoint site they control;
- answers must cite sources;
- policies must respect who may read them.

## Options

1. **Uploaded files.**
   - Pros: simplest; no permissions to set up; up to 512 MB a file and 500 files.
   - Cons: a copy, not the source of truth; every user sees everything; needs Dataverse search.
2. **SharePoint.**
   - Pros: the real source of truth; respects the user's permissions.
   - Cons: needs a site and end-user authentication; limited to 25 URLs with generative orchestration.
3. **Azure AI Search** (named Foundry IQ since November 2026)**.**
   - Pros: full control of indexing and ranking; scales to large corpora; shared with pro-code apps.
   - Cons: costs money above the free tier; we own the ingestion pipeline and the permission model.
4. **Dataverse tables.**
   - Pros: good for structured facts such as vendor lists.
   - Cons: not for long documents.

## Decision

- **Start:** uploaded files in the baseline (module 02), because every learner can do it.
- **Production design:** SharePoint for policies, so permissions follow the user.
- **Large technical content:** Azure AI Search, deployed with `azd` (module 11).
- **Structured facts:** Dataverse (vendors, assets).

## Consequences

- The policy files live in `src/knowledge/` as Markdown. This gives one copy in Git with readable diffs.
- Moving to SharePoint is a module 02 challenge.
- The design must note that file knowledge ignores document permissions, which is a governance risk. See [threat-model.md](../threat-model.md).
