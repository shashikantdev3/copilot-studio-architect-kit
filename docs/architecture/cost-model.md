# Licensing and cost model

This is the cost model for running Fernhollow Help in production. It is written the way you would present it to a customer: assumptions first, then numbers, then the levers that change them.

> **Status:** an estimate built from published rates (checked 25 Dec 2026, page date 4 Dec 2026). It is not a quote. Prices change; check [research-notes.md, section 3](../research-notes.md#3-licences-and-cost) and the Microsoft pricing pages.

## 1. Who needs which licence

| Person | Count | Needs | Why |
| --- | --- | --- | --- |
| Employees who chat with the agent in Teams | about 1,800 | No extra licence | End users of a published Copilot Studio agent need no special licence. Their usage is paid with Copilot Credits. |
| Employees with Microsoft 365 Copilot | assume 150 | Already licensed | Their employee-facing use under their own identity is not charged in credits. |
| Makers (agent builders) | 4 | Copilot Studio access, plus a premium licence to run apps and flows in the managed environments | Managed Environments rule: all active usage needs a premium licence or pay-as-you-go meter |
| Platform admins | 2 | Admin roles, no extra licence | |

## 2. Credit usage per conversation

| Step | Credits | How often per conversation | Credits |
| --- | --- | --- | --- |
| Generative answer from knowledge | 2 | 2.0 | 4.0 |
| Agent action (tool call, for example asset lookup) | 5 | 0.5 | 2.5 |
| Agent flow (create request, about 10 actions) | 13 per 100 actions | 0.3 flows | 0.4 |
| Classic answer (greeting topic) | 1 | 0.5 | 0.5 |
| **Total per conversation** | | | **about 7.4** |

**Why 2 answers per conversation:** typical internal help-desk chats are short. This is an assumption. Module 12 measures it with real analytics.

## 3. Monthly estimate

| Input | Value |
| --- | --- |
| Employees | 1,800 |
| Monthly active share | 30% (540 people) |
| Conversations per active person per month | 6 |
| Conversations per month | 3,240 |
| Of which by Microsoft 365 Copilot users (not charged) | about 8% (270) |
| Charged conversations | 2,970 |
| Credits per conversation | 7.4 |
| **Credits per month** | **about 22,000** |

Calculate it again with your own numbers: `python scripts/credit_model.py`. The assumptions are in [credit-model.json](../../src/governance/credit-model.json), and [module 16](../../modules/16-architecture-practice/README.md) explains them.

**Cost options:**

- **One prepaid pack** (25,000 credits, 200 USD per month) covers it with some headroom. Unused credits do not roll over.
- **Pay-as-you-go:** you pay for credits used. The price per credit was **not confirmed** on the official page, so this model does not quote it.
- **Above 125% of prepaid capacity**, agents are blocked unless pay-as-you-go is linked. Recommendation: one pack plus a pay-as-you-go billing policy as overflow, with a per-agent monthly limit.

## 4. Azure costs (production-like)

| Service | Choice | Rough monthly cost |
| --- | --- | --- |
| Azure Functions | Flex Consumption | Low; most usage fits in the free grant |
| Azure AI Search | Basic (free tier has no SLA and may be deleted when inactive) | Fixed monthly price for Basic; check the pricing page |
| Application Insights | Pay per GB ingested | Low at this volume |
| Foundry model (only if used for prompts) | Pay per token | Depends on usage |

For learning, use the `free` profile instead: about 0 USD within free tiers.

## 5. Levers that change the cost

1. **Topics vs generative answers.** A classic answer costs 1 credit, a generative answer 2. Put very common, fixed questions in topics.
2. **Tool calls.** Each costs 5 credits. Do not call a tool when knowledge can answer.
3. **Tenant graph grounding** costs 10 credits. Leave it off unless the gain is measured.
4. **Microsoft 365 Copilot licences** remove credit charges for those users' employee-facing use.
5. **Autonomous triggers** bill every payload. Filter events before they reach the agent.
6. **Per-agent monthly limits** in the admin center stop one agent from eating the tenant's capacity.

## 6. What to measure after go-live

- Credits per conversation, by agent: Power Platform admin center capacity view.
- Share of answers from topics vs generative answers: Copilot Studio analytics.
- Tool calls per conversation.
- Cost per resolved request, compared with the old email process.

Module 16 asks you to build this model for a different scenario and defend it in a design review.
