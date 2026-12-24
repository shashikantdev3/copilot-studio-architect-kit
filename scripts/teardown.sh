#!/usr/bin/env bash
# Removes the Fernhollow Help agent and solutions from a Power Platform environment.
# Same steps as teardown.ps1. Deleting an unmanaged solution only removes the container,
# so the agent is deleted first. For the Azure parts run: azd down --force --purge
#
# Usage: ./scripts/teardown.sh --environment-url https://yourorg.crm.dynamics.com [--yes]
set -uo pipefail

ENV_URL=""
YES=0
while [[ $# -gt 0 ]]; do
  case "$1" in
    --environment-url) ENV_URL="${2:-}"; shift 2 ;;
    --yes|-y) YES=1; shift ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done
if [[ ! "$ENV_URL" =~ ^https://[a-zA-Z0-9-]+\.crm[0-9]*\.dynamics\.com/?$ ]]; then
  echo "Pass --environment-url https://<org>.crm.dynamics.com" >&2; exit 2
fi
command -v pac >/dev/null 2>&1 || { echo "pac was not found. See scripts/setup.sh."; exit 1; }

pac env select --environment "$ENV_URL" || { echo "Could not select the environment. Run scripts/setup.sh once to sign in."; exit 1; }
pac env who

if [[ $YES -eq 0 ]]; then
  read -r -p "Delete the Fernhollow Help agent and the Fernhollow solutions from this environment? This cannot be undone. (y/N) " answer
  [[ "$answer" =~ ^([yY]|[yY][eE][sS])$ ]] || { echo "Stopped. Nothing was deleted."; exit 0; }
fi

echo; echo "==> Deleting the agent fhw_fernhollowHelp"
pac copilot delete --bot fhw_fernhollowHelp --confirm || echo "Could not delete the agent with pac. Delete \"Fernhollow Help\" in Copilot Studio instead."

for name in FernhollowAgents FernhollowCore; do   # reverse of import order
  echo; echo "==> Deleting solution $name"
  pac solution delete --solution-name "$name" || echo "Could not delete $name (it may already be gone)."
done

cat <<'NOTE'

Check in the maker portal (https://make.powerapps.com > Solutions > Default solution) for anything left with the fhw_ prefix:
  - environment variables fhw_ApprovalLimitEur, fhw_AssetApiBaseUrl and fhw_ProcurementApprovers
  - knowledge files you uploaded (they are deleted with the agent)
Delete them by hand if they remain, or reset the developer environment.

Azure parts: azd down --force --purge
NOTE
