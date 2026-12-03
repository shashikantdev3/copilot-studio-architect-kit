# Sample data

Sample Dataverse rows for the Fernhollow tables arrive with module 05 (Request, Asset, Vendor). All data is fictional.

**Plan for loading it:**

- **Windows:** `pac data import --data src/data/<file>.zip`. This uses the Configuration Migration format, and `pac data` runs on Windows only.
- **macOS and Linux:** a small script that calls the Dataverse Web API with your `pac` or `az` sign-in.

The setup script will load this data once the tables exist. Until then there is nothing to load.
