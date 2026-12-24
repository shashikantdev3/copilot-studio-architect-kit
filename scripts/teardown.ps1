<#
.SYNOPSIS
  Removes the Fernhollow Help agent and solutions from a Power Platform environment.

.DESCRIPTION
  Deleting an UNMANAGED solution removes only the solution container, not the things inside it.
  So this script:
    1. deletes the agent (pac copilot delete), which removes its topics and instructions;
    2. deletes the FernhollowAgents and FernhollowCore solutions;
    3. tells you what may remain (environment variable definitions, uploaded knowledge files).
  The cleanest teardown is to reset or delete your developer environment (an admin may need to do that).

  For the Azure parts, run:  azd down --force --purge

.EXAMPLE
  ./scripts/teardown.ps1 -EnvironmentUrl https://yourorg.crm.dynamics.com
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^https://[a-zA-Z0-9-]+\.crm[0-9]*\.dynamics\.com/?$')]
    [string] $EnvironmentUrl,

    [switch] $Yes
)

$ErrorActionPreference = 'Stop'
$AgentSchemaName = 'fhw_fernhollowHelp'

if (-not (Get-Command pac -ErrorAction SilentlyContinue)) { Write-Host 'pac was not found. See scripts/setup.ps1.'; exit 1 }

& pac env select --environment $EnvironmentUrl
if ($LASTEXITCODE -ne 0) { throw 'Could not select the environment. Run scripts/setup.ps1 once to sign in.' }
& pac env who

if (-not $Yes) {
    $answer = Read-Host 'Delete the Fernhollow Help agent and the Fernhollow solutions from this environment? This cannot be undone. (y/N)'
    if ($answer -notmatch '^(y|yes)$') { Write-Host 'Stopped. Nothing was deleted.'; exit 0 }
}

Write-Host "`n==> Deleting the agent $AgentSchemaName"
& pac copilot delete --bot $AgentSchemaName --confirm
if ($LASTEXITCODE -ne 0) { Write-Host 'Could not delete the agent with pac. Delete "Fernhollow Help" in Copilot Studio instead.' -ForegroundColor Yellow }

foreach ($name in @('FernhollowAgents', 'FernhollowCore')) {   # reverse of import order
    Write-Host "`n==> Deleting solution $name"
    & pac solution delete --solution-name $name
    if ($LASTEXITCODE -ne 0) { Write-Host "Could not delete $name (it may already be gone)." -ForegroundColor Yellow }
}

@'

Check in the maker portal (https://make.powerapps.com > Solutions > Default solution) for anything left with the fhw_ prefix:
  - environment variables fhw_ApprovalLimitEur, fhw_AssetApiBaseUrl and fhw_ProcurementApprovers
  - knowledge files you uploaded (they are deleted with the agent)
Delete them by hand if they remain, or reset the developer environment.

Azure parts: azd down --force --purge
'@ | Write-Host
