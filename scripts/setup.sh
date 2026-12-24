#!/usr/bin/env bash
# Imports the Fernhollow Help solutions from src/ into an existing Power Platform environment.
# Same steps as setup.ps1. Use a managed developer environment or a sandbox, never production.
#
# Usage:
#   ./scripts/setup.sh --environment-url https://yourorg.crm.dynamics.com [--device-code] [--skip-auth] [--skip-publish] [--yes]
set -euo pipefail

ENV_URL=""
SETTINGS_FILE="deployment-settings.json"
DEVICE_CODE=0
SKIP_AUTH=0
SKIP_PUBLISH=0
YES=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --environment-url) ENV_URL="${2:-}"; shift 2 ;;
    --settings-file) SETTINGS_FILE="${2:-}"; shift 2 ;;
    --device-code) DEVICE_CODE=1; shift ;;
    --skip-auth) SKIP_AUTH=1; shift ;;
    --skip-publish) SKIP_PUBLISH=1; shift ;;
    --yes|-y) YES=1; shift ;;
    -h|--help) sed -n '2,6p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done

if [[ ! "$ENV_URL" =~ ^https://[a-zA-Z0-9-]+\.crm[0-9]*\.dynamics\.com/?$ ]]; then
  echo "Pass --environment-url https://<org>.crm.dynamics.com" >&2
  exit 2
fi

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT_DIR="$REPO_ROOT/out"
SOLUTIONS=(FernhollowCore FernhollowAgents)   # import order matters
AGENT_SCHEMA_NAME="fhw_fernhollowHelp"

step() { printf '\n==> %s\n' "$1"; }

step "Checking for the Power Platform CLI (pac)"
if ! command -v pac >/dev/null 2>&1; then
  echo "pac was not found. Install it, then open a new terminal:"
  echo "  dotnet tool install --global Microsoft.PowerApps.CLI.Tool --version 2.17.1   (needs the .NET SDK 10)"
  echo "  Docs: https://learn.microsoft.com/en-us/power-platform/developer/cli/introduction"
  exit 1
fi

if [[ $SKIP_AUTH -eq 0 ]]; then
  step "Signing in to $ENV_URL"
  echo "pac saves this sign-in on your computer under the name fernhollow-kit. Remove it later with: pac auth clear"
  AUTH_ARGS=(auth create --environment "$ENV_URL" --name fernhollow-kit)
  [[ $DEVICE_CODE -eq 1 ]] && AUTH_ARGS+=(--deviceCode)
  pac "${AUTH_ARGS[@]}"
fi

step "You are connected to this environment"
pac env who
if [[ $YES -eq 0 ]]; then
  echo "Use a managed developer environment or a sandbox, never production."
  read -r -p "Import the Fernhollow solutions here? (y/N) " answer
  if [[ ! "$answer" =~ ^([yY]|[yY][eE][sS])$ ]]; then echo "Stopped. Nothing was imported."; exit 0; fi
fi

SETTINGS_PATH="$REPO_ROOT/$SETTINGS_FILE"
if [[ ! -f "$SETTINGS_PATH" ]]; then
  cp "$REPO_ROOT/src/solutions/deployment-settings.template.json" "$SETTINGS_PATH"
  echo "Created $SETTINGS_FILE from the template. It is git-ignored. Edit it to point at your own endpoints."
fi
# If the Azure parts are deployed (or you set your own endpoint in azd), use that URL.
# Runs every time, because azd up often comes after the first setup. It never changes a value you set.
PLACEHOLDER="https://REPLACE-WITH-FUNCTION-HOST.azurewebsites.net/api"
if grep -qF "$PLACEHOLDER" "$SETTINGS_PATH" && command -v azd >/dev/null 2>&1; then
  API_URL="$(azd env get-value ASSET_API_BASE_URL 2>/dev/null || true)"
  if [[ "$API_URL" == https://* ]]; then
    sed -i.bak "s#${PLACEHOLDER}#${API_URL}#" "$SETTINGS_PATH" && rm -f "$SETTINGS_PATH.bak"
    echo "Set fhw_AssetApiBaseUrl to $API_URL (from azd)."
  fi
fi

step "Packing solutions from src/solutions"
mkdir -p "$OUT_DIR"
for name in "${SOLUTIONS[@]}"; do
  pac solution pack --zipfile "$OUT_DIR/$name.zip" --folder "$REPO_ROOT/src/solutions/$name" --packagetype Unmanaged
done

step "Importing FernhollowCore (with deployment settings)"
pac solution import --path "$OUT_DIR/FernhollowCore.zip" --settings-file "$SETTINGS_PATH" --publish-changes

step "Importing FernhollowAgents"
pac solution import --path "$OUT_DIR/FernhollowAgents.zip" --publish-changes

if [[ $SKIP_PUBLISH -eq 0 ]]; then
  step "Publishing the agent"
  if ! pac copilot publish --bot "$AGENT_SCHEMA_NAME"; then
    echo "Automatic publish did not work. Publish it in Copilot Studio instead (step 3 below)."
  fi
fi

step "Done with the automated part. Now do these steps in Copilot Studio (https://copilotstudio.microsoft.com):"
cat <<'STEPS'
  1. Pick this environment (top right) and open the agent "Fernhollow Help".
  2. Knowledge > Add knowledge > Upload file: add the seven files from src/knowledge/ (not README.md).
     Wait until each shows "Ready". (Module 02 explains why this is not scripted.)
  3. Select Publish. (Needed before you can share or add channels.)
  4. Test: ask "How many leave days can I carry over?" in the test pane. The answer should say 5 days and cite hr-leave-policy.md.
  5. Optional: Channels > Teams and Microsoft 365 Copilot, to chat in Teams.

Later modules add connections (for example the asset API connector). Create those when the module tells you.
Record what worked or failed in docs/verification.md if you are helping verify the repo.
STEPS
