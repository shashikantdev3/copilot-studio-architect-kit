# Costs and licences

Read this before module 00. It tells you what you need, what it costs and who has to switch it on.

**Checked:** 25 December 2026 (sections 2 and 3; the rest on 3 December 2026). Sources and page dates are in [docs/research-notes.md](docs/research-notes.md). Prices and rules change often, so check the linked pages before you spend money.

## 1. The honest summary

- **No free path.** There is no fully free way to learn Copilot Studio today.
- **Trial.** The **Copilot Studio trial** works with an **organizational (Microsoft Entra ID) account** only, not a personal Microsoft account. You can build and test agents in the test pane, but you **cannot publish** them.
- **Developer Plan.** Signing up for the **Power Apps Developer Plan** no longer gives you an environment. **Unmanaged developer environments** are retired:
  - no new ones since 15 Nov 2026;
  - suspended from 15 Dec 2026;
  - deleted from 15 Jan 2027.
- **Managed environments.** A **managed developer environment** or a **sandbox** is now the normal place to practise. Running apps and flows in a managed environment needs a **premium licence** per active user. From February 2027, unlicensed users are blocked.
- **Guests.** **Guest accounts** cannot use Copilot Studio at all.

So most learners use an existing team or enterprise tenant, where an admin gives them an environment and a licence. See "Choose your setup" in the [README](README.md#choose-your-setup) for every path, including local-only work.

## 2. What you need, by module

| Modules | Minimum you need | Label |
| --- | --- | --- |
| 00 (read and plan), 16 | Nothing | `free-tier` |
| 07 to 15, the local tasks | Nothing. Python on your laptop | `free-tier` |
| 01 to 03 | Copilot Studio trial, organizational account, any environment you can build in | `trial` |
| 00 (import), 04 to 08, 12, 14 | Premium licence, managed developer environment or sandbox | `needs-licence` |
| 09, 10, 13 to 15 | As above, plus an admin for some steps. Module 10 has one task with Microsoft 365 Copilot Chat only | `needs-licence` `needs-admin` |
| 11 and the Azure parts | Azure subscription. `free` profile: free tiers; `payg` profile: paid services | `free-tier` or `payg` |

## 3. Copilot Studio costs

Copilot Studio agents use **Copilot Credits**. You get them in one of two ways:

- **Prepaid packs:** 25,000 credits for 200 USD per pack per month ([pricing page](https://www.microsoft.com/en-us/copilot/pricing/copilot-studio)). Unused credits do not roll over.
- **Pay-as-you-go:** an Azure subscription linked to the environment through a billing policy. You pay monthly for what you use.

What common actions cost ([source](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management)):

| Action | Credits |
| --- | --- |
| Classic answer (a fixed topic reply) | 1 |
| Generative answer (from knowledge) | 2 |
| Agent action (a tool call) | 5 |
| Tenant graph grounding | 10 |
| Agent flow actions | 13 per 100 actions |
| Prompt with a basic or a standard model | 1 or 15 per 10 responses |
| Prompt with a premium model | 10 per 1,000 tokens |
| Content processing (for example, reading a PDF) | 8 per page |

**Good news for learners:**

- Agent flow runs **from the test chat are free**.
- Use by people with a **Microsoft 365 Copilot licence**, in employee-facing agents under their own identity, is **not charged**. Autonomous runs and computer use are still charged.

**When the credits run out:** agents stop at 125% of the prepaid amount, unless pay-as-you-go is on.

A worked monthly estimate for the reference solution is in [docs/architecture/cost-model.md](docs/architecture/cost-model.md). To calculate your own, use the calculator in [module 16](modules/16-architecture-practice/README.md).

## 4. Azure costs

| Profile | What it deploys | Expected cost |
| --- | --- | --- |
| `free` | Azure Functions (Flex Consumption), Azure AI Search Free, Storage, Log Analytics | About 0 USD within free grants and free tiers. It still needs a subscription with a payment method. |
| `payg` | `free` plus a Microsoft Foundry model deployment and a budget alert | A few USD if you tear it down after each session. You pay per token. |

**Limits and conditions:**

- **Azure AI Search Free** (the service is also called Foundry IQ since November 2026)**:** 50 MB, 3 indexes, one per subscription. It may be deleted when inactive.
- **Azure free account:** 200 USD credit for 30 days. Free-trial subscriptions cannot get model quota increases, so plan on pay-as-you-go for model work.
- **Teardown:** always run `azd down --force --purge` when you finish.

## 5. Who has to do what

| Step | Who | Label |
| --- | --- | --- |
| Create a managed developer environment or sandbox | Power Platform admin (or you, if your tenant allows it and has capacity) | `needs-admin` |
| Give you a premium or Copilot Studio licence | Licence admin | `needs-admin` |
| Turn on Managed Environments | Power Platform admin | `needs-admin` |
| Import solutions, build agents | You (Environment Maker; System Customizer to import) | |
| Create security roles and column security (module 05) | System Administrator of the environment (normally you, in your own trial or developer environment) | `needs-admin` |
| Publish to Teams for yourself and shared users | You | |
| Publish to everyone in the org | Teams or Microsoft 365 admin approves | `needs-admin` |
| Set up pay-as-you-go billing | Environment admin plus Azure subscription Owner or Contributor | `needs-admin` |
| Entra app registration and admin consent | Entra admin | `needs-admin` |

The full table, with sources, is in [docs/research-notes.md, section 4](docs/research-notes.md#4-what-needs-an-admin).

## 6. Things we could not confirm

These are listed as **NOT CONFIRMED** in the research notes:

- how long the first Copilot Studio trial lasts;
- whether the HTTP connector is premium;
- the exact admin roles that can allocate Copilot Credits.

If you find the answer on learn.microsoft.com, please send a PR with the link and date.
