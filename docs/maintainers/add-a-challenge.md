# Add a challenge or task in 15 minutes

## A challenge

Challenges are open-ended features that learners build in their fork. They live in `modules/NN-name/CHALLENGES.md`.

1. Pick the next free ID in that module: `C<module>.<n>`, for example `C02.4`. Never reuse an ID.
2. Copy this block to the end of the file:

   ```markdown
   ## C02.4 Short title in plain words

   - **Cost:** `trial`
   - **Difficulty:** starter
   - **Level:** `architect`

   What to build, in two or three sentences. Say what the learner will learn, not how to click.

   **Done when:**

   - a measurable result, for example "the agent answers Q01 to Q05 with a citation to the SharePoint page"
   - evidence in the PR (screenshots or an eval run)

   **Hints:** one or two links to learn.microsoft.com.
   ```

3. Use only these values:
   - **Cost:** one or more of `free-tier`, `trial`, `payg`, `needs-licence`, `needs-admin`.
   - **Difficulty:** `starter`, `intermediate` or `advanced`.
   - **Level:** `architect`, `senior` or `principal`. Pick by the kind of decision, not the amount of work ([role levels](../role-levels.md)).
4. Add a row for it to [docs/challenges.md](../challenges.md), with its Cost, Difficulty and Level.
5. Run `python scripts/check_repo.py labels`. It must say `ok`.

## A task

Tasks are the guided steps inside a module README. Each one needs this shape, because CI checks it:

```markdown
### Task 3: Do the thing

**Cost:** `trial` · **Time:** 15 min

Steps...

**Verify:** how the learner knows it worked.
```

## Good challenges

- **Have one clear outcome** that a reviewer can check from the PR alone.
- **Have a free or trial version** where possible. If not, say why in the text.
- **Teach an architect skill:**
  - a trade-off;
  - a decision with an ADR;
  - a measurement;
  - a security control.
- **Are not "follow these steps".** The module tasks already do that.
