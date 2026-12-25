# Sample data

Fictional data for Fernhollow: rows for the three Dataverse tables from [module 05](../../modules/05-dataverse-and-security/README.md), and three reference lists you use when you build security and approvals. All people, devices and vendors are invented. Vendors have codes only, so nobody mistakes them for real organizations.

## Table rows

| File | Table | Rows | Notes |
| --- | --- | --- | --- |
| [assets.csv](assets.csv) | Asset (`fhw_asset`) | 34 | The same devices as the asset API's `sample_assets.json`. Every person in `people.csv` has the devices for their role, and each region has a loan tablet. Statuses are a snapshot of 1 December 2026. |
| [vendors.csv](vendors.csv) | Vendor (`fhw_vendor`) | 14 | V-011, V-013 and V-014 are **not** approved. Used by challenge C02.3. |
| [requests.csv](requests.csv) | Request (`fhw_request`) | 15 | Every category, urgency and status appears. Open Procurement requests follow the default approval limit (500 EUR), and an unapproved vendor for a safety-critical item always needs approval. |

## Reference lists (not tables)

| File | Rows | Use it for |
| --- | --- | --- |
| [people.csv](people.csv) | 21 | Who works where, who their line manager is, and which security role they get. Use it to choose test users (module 05) and approvers (module 06). The other 1,779 employees are not listed. |
| [approval-matrix.csv](approval-matrix.csv) | 4 | The approval bands from the purchasing policy, in a form a flow or a test can read. |
| [security-roles.csv](security-roles.csv) | 12 | The exact table privileges for the four security roles. |

**The email addresses do not exist.** They end in `.example`, a reserved name. To test approvals and email, use your own test accounts and put their addresses in `fhw_ProcurementApprovers`. Never send test mail to an address from these files.

Unit tests compare all files with each other and with the policies: `python -m pytest -q src/azure/asset_api/tests`.

## Column names

The column headers are the column **display names** from the [data model](../../docs/architecture/data-model.md), so the import maps them without changes.

## How to load it

**Today, in the maker portal:** open each table and use **Import**, then **Import data**, and choose the CSV. Two rules:

- Load Vendor and Asset before Request, because Request looks them up.
- Vendor code and Asset tag must be **alternate keys** first. Without them, the lookup columns do not appear in the mapping ([dataflow mapping](https://learn.microsoft.com/en-us/power-query/dataflows/get-best-of-standard-dataflows), 2026-11-09).

Module 05, tasks 2 and 3 have the steps.

**Later, scripted:**

- **Windows:** `pac data import` with a Configuration Migration file. `pac data` runs on Windows only.
- **macOS and Linux:** a script that calls the Dataverse Web API.

Both wait until the tables come from a real export (challenge C05.1). Not yet built or tested.
