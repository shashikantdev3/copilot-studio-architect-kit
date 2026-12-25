# Module 11 challenges

Pick one, open a **Claim a challenge** issue, build it in your fork, and send a PR. See [CONTRIBUTING.md](../../CONTRIBUTING.md).

## C11.1 Questions the way people ask them

- **Cost:** `free-tier`
- **Difficulty:** starter
- **Level:** `architect`

The search lab scores 29 of 29, but the questions use the words of the policies. Write a harder set and improve search without a model.

**Done when:**

- 20 new questions use everyday words, with the expected policy file;
- the score before and after your change is in your notes;
- the change is one of: a word list, better headings, or a different cut;
- the original 29 questions still score at least 28.

**Hints:** ask two people who have not read the policies. A word list needs an owner too.

## C11.2 A hybrid index, measured

- **Cost:** `payg`
- **Difficulty:** advanced
- **Level:** `senior`

Add vectors to the policy index and compare keyword, vector and hybrid search.

**Done when:**

- the three ways are scored with the questions of C11.1;
- the index vectorises the question by itself, as the Copilot Studio page describes;
- the cost for indexing and for 1,000 questions is measured, not guessed;
- everything is deployed from code and removed with `azd down`.

**Hints:** 37 sections are cheap. Think about what changes at 400,000.

## C11.3 The pro-code API behind the agent

- **Cost:** `payg` `needs-licence`
- **Difficulty:** advanced
- **Level:** `senior`

Connect the RAG API of the sibling repo to Fernhollow Help, safely.

**Done when:**

- the API refuses calls without a valid sign-in, and tests show it;
- the agent shows the API's sources to the user without changing them;
- when the API is slow or down, the user gets a clear message within 15 seconds;
- the contract from task 5 is in the repo, and both sides are tested against it.

**Hints:** decide first who writes the final sentence: the API's model or the agent's.

## C11.4 Build, buy or wait

- **Cost:** `free-tier`
- **Difficulty:** advanced
- **Level:** `principal`

A Fernhollow director wants "our own AI" for 4,000 manuals. Write the decision paper.

**Done when:**

- three options are compared over three years: built-in, fusion, and do nothing for six months;
- people cost is included, not only licences and Azure;
- each option has the first sign that it is failing;
- the paper is at most two pages and ends with one recommendation.

**Hints:** the largest cost is usually the team that keeps it alive.
