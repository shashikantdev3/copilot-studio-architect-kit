<#
.SYNOPSIS
  Imports the Fernhollow Help solutions from src/ into an existing Power Platform environment.

.DESCRIPTION
  1. Checks that the Power Platform CLI (pac) is installed.
  2. Signs in to your environment (browser or device code).
  3. Shows the environment and asks you to confirm.
  4. Packs FernhollowCore and FernhollowAgents from src/solutions into out/.
  5. Imports Core (with your deployment settings), then Agents, and publishes customizations.
  6. Tries to publish the agent.
  7. Prints the steps that still need the Copilot Studio UI.

  Use a managed developer environment or a sandbox. Never use a production environment.

.EXAMPLE
  ./scripts/setup.ps1 -EnvironmentUrl https://yourorg.crm.dynamics.com
.EXAMPLE
  ./scripts/setup.ps1 -EnvironmentUrl https://yourorg.crm.dynamics.com -DeviceCode -Yes
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^https://[a-zA-Z0-9-]+\.crm[0-9]*\.dynamics\.com/?$')]
    [string] $EnvironmentUrl,

    [string] $SettingsFile = 'deployment-settings.json',

    [switch] $DeviceCode,

    [switch] $SkipAuth,

    [switch] $SkipPublish,

    [switch] $Yes
)

$ErrorActionPreference = 'Stop'
$RepoRoot = Split-Path -Parent $PSScriptRoot
$OutDir = Join-Path $RepoRoot 'out'
$Solutions = @('FernhollowCore', 'FernhollowAgents')   # import order matters
$AgentSchemaName = 'fhw_fernhollowHelp'

function Write-Step([string] $Text) { Write-Host "`n==> $Text" -ForegroundColor Cyan }
function Invoke-Pac {
    & pac @args
    if ($LASTEXITCODE -ne 0) { throw "pac $($args -join ' ') failed with exit code $LASTEXITCODE" }
}

# 1. pac installed?
Write-Step 'Checking for the Power Platform CLI (pac)'
if (-not (Get-Command pac -ErrorAction SilentlyContinue)) {
    Write-Host 'pac was not found. Install it one of these ways, then open a new terminal:' -ForegroundColor Yellow
    Write-Host '  dotnet tool install --global Microsoft.PowerApps.CLI.Tool --version 2.17.1   (needs the .NET SDK 10)'
    Write-Host '  or the Power Platform Tools extension for VS Code'
    Write-Host '  Docs: https://learn.microsoft.com/en-us/power-platform/developer/cli/introduction'
    exit 1
}
pac help | Select-Object -First 3

# 2. Sign in
if (-not $SkipAuth) {
    Write-Step "Signing in to $EnvironmentUrl"
    Write-Host 'pac saves this sign-in on your computer under the name fernhollow-kit. Remove it later with: pac auth clear'
    $authArgs = @('auth', 'create', '--environment', $EnvironmentUrl, '--name', 'fernhollow-kit')
    if ($DeviceCode) { $authArgs += '--deviceCode' }
    Invoke-Pac @authArgs
}

# 3. Confirm the environment
Write-Step 'You are connected to this environment'
Invoke-Pac env who
if (-not $Yes) {
    Write-Host 'Use a managed developer environment or a sandbox, never production.' -ForegroundColor Yellow
    $answer = Read-Host 'Import the Fernhollow solutions here? (y/N)'
    if ($answer -notmatch '^(y|yes)$') { Write-Host 'Stopped. Nothing was imported.'; exit 0 }
}

# 4. Deployment settings
$settingsPath = Join-Path $RepoRoot $SettingsFile
if (-not (Test-Path $settingsPath)) {
    Copy-Item (Join-Path $RepoRoot 'src/solutions/deployment-settings.template.json') $settingsPath
    Write-Host "Created $SettingsFile from the template. It is git-ignored. Edit it to point at your own endpoints." -ForegroundColor Yellow
}
# If the Azure parts are deployed (or you set your own endpoint in azd), use that URL.
# Runs every time, because azd up often comes after the first setup. It never changes a value you set.
$placeholder = 'https://REPLACE-WITH-FUNCTION-HOST.azurewebsites.net/api'
$settings = [IO.File]::ReadAllText($settingsPath)
if ($settings.Contains($placeholder) -and (Get-Command azd -ErrorAction SilentlyContinue)) {
    # azd writes to stderr when there is no azd environment yet. Windows PowerShell 5.1 would stop here.
    $ErrorActionPreference = 'Continue'
    $apiUrl = "$(& azd env get-value ASSET_API_BASE_URL 2>$null)".Trim()
    $azdExit = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    if ($azdExit -eq 0 -and $apiUrl -match '^https://') {
        [IO.File]::WriteAllText($settingsPath, $settings.Replace($placeholder, $apiUrl))   # UTF-8 without a byte order mark
        Write-Host "Set fhw_AssetApiBaseUrl to $apiUrl (from azd)."
    }
}

# 5. Pack
Write-Step 'Packing solutions from src/solutions'
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
foreach ($name in $Solutions) {
    Invoke-Pac solution pack --zipfile (Join-Path $OutDir "$name.zip") --folder (Join-Path $RepoRoot "src/solutions/$name") --packagetype Unmanaged
}

# 6. Import
Write-Step 'Importing FernhollowCore (with deployment settings)'
Invoke-Pac solution import --path (Join-Path $OutDir 'FernhollowCore.zip') --settings-file $settingsPath --publish-changes

Write-Step 'Importing FernhollowAgents'
Invoke-Pac solution import --path (Join-Path $OutDir 'FernhollowAgents.zip') --publish-changes

# 7. Publish the agent (best effort)
if (-not $SkipPublish) {
    Write-Step 'Publishing the agent'
    & pac copilot publish --bot $AgentSchemaName
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'Automatic publish did not work. Publish it in Copilot Studio instead (step 3 below).' -ForegroundColor Yellow
    }
}

# 8. Manual steps
Write-Step 'Done with the automated part. Now do these steps in Copilot Studio (https://copilotstudio.microsoft.com):'
@'
  1. Pick this environment (top right) and open the agent "Fernhollow Help".
  2. Knowledge > Add knowledge > Upload file: add the seven files from src/knowledge/ (not README.md).
     Wait until each shows "Ready". (Module 02 explains why this is not scripted.)
  3. Select Publish. (Needed before you can share or add channels.)
  4. Test: ask "How many leave days can I carry over?" in the test pane. The answer should say 5 days and cite hr-leave-policy.md.
  5. Optional: Channels > Teams and Microsoft 365 Copilot, to chat in Teams.

Later modules add connections (for example the asset API connector). Create those when the module tells you.
Record what worked or failed in docs/verification.md if you are helping verify the repo.
'@ | Write-Host
