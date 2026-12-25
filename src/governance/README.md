# Governance as text

Files that people can review in a pull request. They describe Fernhollow's rules. Power Platform does not import them.

| File | What it is | Used in |
| --- | --- | --- |
| [agents.json](agents.json) | Each agent, its owners, and what its tools can reach | Modules 13, 15 |
| [credit-model.json](credit-model.json) | The assumptions behind the monthly cost, read by `scripts/credit_model.py` | Module 16 |
| [data-policy.json](data-policy.json) | Which connectors are business, non-business or blocked | Module 15 |
| [example-risky-agent.json](example-risky-agent.json) | An invented agent with design errors, for practice | Modules 13, 15 |
| [sample-inventory.csv](sample-inventory.csv) | An invented tenant inventory with 12 agents, for practice | Module 15 |

`python scripts/check_agents.py risks` and `python scripts/check_agents.py policy` read them.

When you add a tool to an agent, change `agents.json` in the same pull request.
