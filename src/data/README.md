# Sample data

Fictional rows for the Fernhollow Dataverse tables from [module 05](../../modules/05-dataverse-and-security/README.md). All people, devices and vendors are invented. Vendors have codes only, so nobody mistakes them for real organizations.

| File | Table | Rows | Notes |
|---|---|---|---|
| [assets.csv](assets.csv) | Asset (`fhw_asset`) | 8 | The same devices as the asset API's `sample_assets.json`. A unit test keeps them equal. |
| [vendors.csv](vendors.csv) | Vendor (`fhw_vendor`) | 14 | V-011, V-013 and V-014 are **not** approved. Used by challenge C02.3. |
| [requests.csv](requests.csv) | Request (`fhw_request`) | 6 | Status follows the default approval limit (500 EUR) for Procurement requests. |

The column headers are the column **display names** from the [data model](../../docs/architecture/data-model.md), so the import maps them without changes.

## How to load it

**Today, in the maker portal:** open each table and use **Import**, then **Import data**, and choose the CSV. Load Vendor and Asset before Request, because Request looks them up. Module 05, task 3 has the steps.

**Later, scripted:**

- **Windows:** `pac data import` with a Configuration Migration file. `pac data` runs on Windows only.
- **macOS and Linux:** a script that calls the Dataverse Web API.

Both wait until the tables come from a real export (challenge C05.1). Not yet built or tested.
