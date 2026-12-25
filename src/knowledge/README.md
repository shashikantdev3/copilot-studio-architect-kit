# Knowledge files

These are the policy documents Fernhollow Help answers from. All of them are fictional.

| File | Topic | Classification |
| --- | --- | --- |
| [company-offices-and-contacts.md](company-offices-and-contacts.md) | Offices, contacts, on-call, emergencies | Internal |
| [company-service-requests-guide.md](company-service-requests-guide.md) | Request categories, urgency, reply times, statuses | Internal |
| [hr-leave-policy.md](hr-leave-policy.md) | Annual leave | Internal |
| [hr-overtime-and-callout-policy.md](hr-overtime-and-callout-policy.md) | Overtime, call-outs, on-call | Internal |
| [it-devices-and-access-policy.md](it-devices-and-access-policy.md) | Devices, warranty, replacement and prices, access requests | Internal |
| [it-security-basics.md](it-security-basics.md) | Phishing, data classification | Internal |
| [procurement-purchasing-policy.md](procurement-purchasing-policy.md) | Approval limits, vendors | Internal |

## How they are used

- **Module 02:** upload these files to the agent as knowledge (Knowledge, Add knowledge, Upload file). This is a manual step. The setup script reminds you.
- **Module 11:** `azd up` indexes the same files into Azure AI Search, and the agent uses the index as knowledge.
- **Evaluation:** the questions in [../../eval/test-set.csv](../../eval/test-set.csv) are answered from these files.

## Rules for changing them

- **Evaluation set:** if you change a fact, update the evaluation set in the same PR. Otherwise the agent will look wrong when it is right.
- **Sample data:** the approval limits, prices and replacement cycles are also in [../data](../data/README.md). Unit tests compare them, so change both.
- **No confidential content:** no real names and nothing confidential. File knowledge is visible to every user of the agent (see the [threat model](../../docs/architecture/threat-model.md)).
