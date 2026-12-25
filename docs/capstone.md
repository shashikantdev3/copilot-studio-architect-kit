# Capstone, mini-projects and mock interviews

The capstone is the proof that you can do the job at your [level](role-levels.md). You build a real change to Fernhollow Help and defend it in a design review, the same way an architect does on a real project.

## 1. The capstone brief

**Scenario:** Fernhollow Wind Services wants Fernhollow Help to handle **device replacement end to end**:

- a field technician reports a broken device in Teams;
- the agent checks the device (asset API) and the replacement policy (knowledge);
- the agent raises an IT request, and after the service desk has checked the device, a Procurement request for the new one in the technician's name;
- the request goes to approval when the cost is above the limit;
- the technician is told the outcome.

Pick the tier that matches your level. Each tier includes the work of the tier before it.

| | Tier 1: architect | Tier 2: senior architect | Tier 3: principal architect |
| --- | --- | --- | --- |
| **Scope** | The replacement flow inside Fernhollow Help | Fernhollow Help plus a separate approvals agent, across dev, test and production | Device replacement as one use case in a programme of 10 to 20 agents |
| **Must build** | Topic, prompt, tools and agent flow for the replacement, with the approval limit read from an environment variable | Multi-agent hand-off, Entra ID-protected asset API, ALM pipeline with an evaluation gate | Tier 2 working, plus a programme design: environment strategy, tool standard, licensing model, operating model |
| **Main question you answer** | "Does it work, and is it the simplest design?" | "Can other teams build on it safely?" | "Should the organization run its agents this way, and what will it cost?" |
| **Modules you need** | 00 to 07 | 00 to 14 | All, including the principal work list of [module 16](../modules/16-architecture-practice/README.md) |

### Deliverables

Every tier hands in the same five things. The depth grows with the tier.

| Deliverable | Tier 1 | Tier 2 | Tier 3 |
| --- | --- | --- | --- |
| **1. Working solution change** | A PR to `src/solutions` from a real export; CI green; a demo video or screenshots | Several solutions with deployment settings for each environment; a pipeline run | Tier 2, plus the reference setup other teams would copy |
| **2. ADRs** | 2 or more (for example topic or flow, tool credentials) | 4 or more, including multi-agent and identity | 6 or more, including platform choice per use case and the licence model |
| **3. Threat model delta** | New tools and their controls | New trust boundaries across agents and environments | Programme-level risks: orphaned agents, maker credentials at scale, data policy gaps |
| **4. Licensing and cost estimate** | Credits per conversation and per month for this agent | Per environment, including test runs and pay-as-you-go overflow | Programme budget for 12 months, with the three numbers that move it most |
| **5. Evaluation results** | The eval set plus 10 replacement questions, with a pass rate | Thresholds that block a release in the pipeline | A portfolio quality dashboard design: what every agent must report |

**Rules for every claim:** licensing, credit rates and preview status must link to learn.microsoft.com with the page date. Write "not confirmed" when you could not check something.

**Where it goes:**

- **Tier 1 and 2:** a PR to this repo with the `capstone` and `level: …` labels.
- **Tier 3:** a PR with `docs/capstone/<your-handle>/`, holding the programme design and the strategy paper.

## 2. The design review rubric

A reviewer scores each criterion from 0 to 3:

- **0:** missing;
- **1:** present but weak;
- **2:** solid;
- **3:** what you would show a client.

The **pass mark** differs per level. The criteria are the same, so you can see what "more senior" means.

| # | Criterion | What a 3 looks like | Pass: architect | Pass: senior | Pass: principal |
| --- | --- | --- | --- | --- | --- |
| 1 | **Fit to the problem** | The design solves the stated problem, and says what it does not solve | 2 | 2 | 3 |
| 2 | **Logic placement** | Each piece is in the right place (instructions, topic, prompt, flow, tool, knowledge), with reasons | 2 | 3 | 3 |
| 3 | **Tools and credentials** | Every tool has a precise description, safe input filling and recorded credentials | 2 | 3 | 3 |
| 4 | **Identity and data access** | It is clear who can see and change what, end to end | 1 | 2 | 3 |
| 5 | **ALM and configuration** | No hard-coded settings; repeatable deployment to each environment | 1 | 2 | 3 |
| 6 | **Quality evidence** | Eval results with a pass rate and a threshold; failures explained | 2 | 2 | 3 |
| 7 | **Security and responsible AI** | Threat model delta with tested controls, including prompt injection | 1 | 2 | 3 |
| 8 | **Cost and licensing** | A credit estimate with sources and assumptions; cost controls named | 1 | 2 | 3 |
| 9 | **Decisions recorded** | ADRs show the options, the choice and its consequences | 2 | 2 | 3 |
| 10 | **Programme view** | How this fits many agents, teams and environments; the operating model | 0 | 1 | 3 |
| 11 | **Communication** | The reviewer understands the design in 10 minutes; the executive summary fits on one page | 1 | 2 | 3 |

**To pass:**

- every criterion is at or above the pass mark for your level;
- the solution change works in a real environment.

**How to run a review:**

1. The candidate gets 10 minutes to present.
2. Reviewers ask questions for 20 minutes, using the probes in [role levels](role-levels.md).
3. Reviewers score in writing within 2 days, with one sentence per score.

See [REVIEWING.md](maintainers/REVIEWING.md) for the review style.

## 3. Mini-projects

These are smaller and come before the capstone. Each one fits in a weekend.

### Month 1 mini-project: "Ask Fernhollow about my device"

**After modules:** 00 to 04.

**Build:**

- Fernhollow Help answers "Is my device still under warranty, and can I get a replacement?";
- it uses the asset API tool for the device and knowledge for the replacement policy;
- it offers to raise a request through the agent flow.

**Hand in:**

- a PR or a fork link with the exported solution;
- a tools design table (module 04, task 1);
- 10 eval questions with results;
- one ADR.

**Done when:** 9 of the 10 questions pass, and the test pane shows that the **Check my device** topic (module 04, task 5) refuses a tag that belongs to another person. The API itself does not check this: name that as a residual risk in the ADR.

### Month 2 mini-project: "Requests with approval, from dev to test"

**After modules:** 05 to 08.

**Build:**

- requests move from the SharePoint list to Dataverse (module 05);
- approvals are added for amounts above `fhw_ApprovalLimitEur` (module 06);
- the work is deployed from a development to a test environment with a deployment settings file.

**Hand in:**

- the solution diff;
- the deployment settings template (no IDs);
- a threat model delta;
- a credit estimate for 1,000 requests a month.

**Done when:**

- the same solution runs in both environments with different limits;
- an approval round trip works;
- the estimate cites the credit rates page.

## 4. Mock interview scenarios

Practise these out loud, 15 to 30 minutes each. Model answer outlines are in [interview prep](interview-prep.md#part-2-system-design-scenarios).

| # | Scenario | Level | Model outline |
| --- | --- | --- | --- |
| 1 | Design an employee help agent for 1,800 staff, mostly field workers in Teams | architect | [Scenario 1](interview-prep.md#scenario-1-employee-help-agent-for-1800-staff-the-fernhollow-design) |
| 2 | Copilot Studio or pro-code for a new use case, and when to combine them | senior | [Scenario 2](interview-prep.md#scenario-2-should-we-build-this-in-copilot-studio-or-pro-code) |
| 3 | An autonomous agent that processes incoming purchase requests | senior | [Scenario 4](interview-prep.md#scenario-4-an-autonomous-agent-that-processes-incoming-purchase-requests) |
| 4 | Governing 200 makers | principal | [Scenario 3](interview-prep.md#scenario-3-governing-200-makers) |
| 5 | Inheriting 140 agents with no owners and a doubled credit bill | principal | [Scenario 5](interview-prep.md#scenario-5-inheriting-140-agents-with-no-owners) |

**How to practise:**

- ask a peer to play the interviewer;
- use the probes in [role levels](role-levels.md);
- score yourself with the rubric in section 2.
