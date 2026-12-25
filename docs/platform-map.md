# Platform map: the parts that this course does not teach

Copilot Studio is one part of a larger platform. An architect must know when another part is the better answer. One minute for each.

Checked on 25 December 2026.

```mermaid
flowchart TB
  users([People]) --> apps[Power Apps<br/>screens]
  users --> pages[Power Pages<br/>websites]
  users --> agents[Copilot Studio<br/>conversations]
  apps & pages & agents --> flows[Power Automate<br/>steps and approvals]
  apps & pages & agents & flows --> dv[(Dataverse<br/>data and permissions)]
  dv --> bi[Power BI<br/>numbers over time]
  flows --> desk[Desktop flows<br/>old programs]
```

| Part | What it does | Better than an agent when... | In this course |
| --- | --- | --- | --- |
| **Power Apps** | Screens and forms | People enter the same fields many times a day, or work offline | No. The tables of module 05 can feed one |
| **Power Pages** | Websites for people outside the company | Customers need pages, sign-up and forms | No |
| **Cloud flows** (Power Automate) | "When this happens, do that" | The rule is fixed and nobody needs to talk | Module 06 |
| **Desktop flows** (Power Automate) | Clicks through old programs without an API | There is really no API | No |
| **Computer use** | An agent that uses a screen like a person | The screen changes too often for a desktop flow, and a person watches | No. Try the API first |
| **AI Builder** and prompts | One AI step: read an invoice, sort a text | You need one answer, not a conversation | Prompts: module 03 |
| **Power BI** | Reports from many rows | The question is about trends and numbers | No |
| **Voice** | Agents on the phone | Hands are busy, or people prefer to call | No. It costs more credits for each minute |
| **Other channels** | Website, WhatsApp, own app | Users are not in Teams | Module 15 shows how to block them |

## Three questions to choose

1. **Is it a conversation?** If not, an app or a flow is simpler and cheaper.
2. **Is there an API?** If yes, use it. Clicking through a screen is the last choice, because each new screen design breaks it.
3. **Who are the users?** Employees in Teams, customers on a website and callers on the phone need different sign-in, licences and tests.

## Read more

- [Power Platform overview](https://learn.microsoft.com/en-us/power-platform/)
- [Computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use)
- [Channels](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-fundamentals-publish-channels)
- [Old names and new names](names-old-and-new.md)
