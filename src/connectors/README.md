# Custom connectors

| Folder | API | Used in |
| --- | --- | --- |
| [fernhollow-assets](fernhollow-assets/) | Fernhollow asset lookup API (`src/azure/asset_api`, deployed with `azd up`) | Module 04 |

## Files

The files use the format of the Power Platform connector CLI (`paconn`) and of the connector import in the maker portal:

| File | What it holds |
| --- | --- |
| `apiDefinition.swagger.json` | The OpenAPI 2.0 definition. Custom connectors need OpenAPI 2.0. |
| `apiProperties.json` | The connection parameters (the function key) and display settings. |

The `host` value is a placeholder:

- module 04 replaces it with your Function host from `azd env get-values`;
- the function key is entered when you create the connection, so it is never stored in the repo.

## Why a function key and not Entra ID OAuth?

OAuth needs an app registration and admin consent, which many learners cannot get. The trade-off is recorded in the [threat model](../../docs/architecture/threat-model.md#4-residual-risks-we-accept-for-the-course). Module 09 has a challenge to switch to Entra ID.

## Not in a solution yet

The connector is added to the FernhollowAgents solution in module 04, after a real export confirms the exact source layout. Until then you create it from these files in the maker portal: **Custom connectors**, then **Import an OpenAPI file**.
