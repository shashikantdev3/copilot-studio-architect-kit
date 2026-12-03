// Azure parts of the Fernhollow Help reference solution.
// Profiles (azd env set DEPLOYMENT_PROFILE <name>):
//   free: Functions Flex Consumption, AI Search Free, Storage, Log Analytics, App Insights
//   payg: free + a Microsoft Foundry model deployment (for prompts) + a budget alert
targetScope = 'subscription'

@minLength(1)
@maxLength(40)
@description('azd environment name. Used in resource names and the azd-env-name tag.')
param environmentName string

@minLength(1)
@description('Azure region. Use one that offers Azure AI Search and Flex Consumption, for example swedencentral or eastus.')
param location string

@description('Object ID of the person running azd. Gets data access to the search index so the postprovision hook can upload documents.')
param principalId string = ''

@allowed([ 'free', 'payg' ])
param deploymentProfile string = 'free'

@allowed([ 'free', 'basic', 'standard' ])
@description('AI Search tier. Free is the default; only one free service is allowed per subscription. basic or standard cost money but have no free-tier limits.')
param searchSku string = 'free'

@description('Use an existing Azure AI Search service instead of creating one, for example https://my-search.search.windows.net. Leave empty to create one.')
param existingSearchEndpoint string = ''

@description('Use an existing Microsoft Foundry (Azure OpenAI) endpoint instead of creating one in the payg profile. Leave empty to create one.')
param existingFoundryEndpoint string = ''

@description('Chat model to deploy in the payg profile. Prompts in Copilot Studio need a chat-completions model.')
param chatModelName string = 'gpt-4.1-mini'

param chatModelVersion string = '2025-04-14'

@description('Model capacity in thousands of tokens per minute. A string because azd passes environment values as text.')
param chatModelCapacity string = '10'

@description('Monthly budget in your billing currency for the payg profile. A string because azd passes environment values as text.')
param budgetAmount string = '10'

@description('Email for budget alerts (payg). Leave empty to skip the budget.')
param budgetContactEmail string = ''

var tags = {
  'azd-env-name': environmentName
  project: 'copilot-studio-architect-kit'
  profile: deploymentProfile
}

resource rg 'Microsoft.Resources/resourceGroups@2024-03-01' = {
  name: 'rg-${environmentName}'
  location: location
  tags: tags
}

module resources 'resources.bicep' = {
  name: 'resources'
  scope: rg
  params: {
    location: location
    tags: tags
    principalId: principalId
    deploymentProfile: deploymentProfile
    searchSku: searchSku
    existingSearchEndpoint: existingSearchEndpoint
    existingFoundryEndpoint: existingFoundryEndpoint
    chatModelName: chatModelName
    chatModelVersion: chatModelVersion
    chatModelCapacity: int(chatModelCapacity)
    budgetAmount: int(budgetAmount)
    budgetContactEmail: budgetContactEmail
  }
}

output AZURE_RESOURCE_GROUP string = rg.name
output DEPLOYMENT_PROFILE string = deploymentProfile
output ASSET_API_BASE_URL string = resources.outputs.assetApiBaseUrl
output ASSET_FUNCTION_APP_NAME string = resources.outputs.functionAppName
output AZURE_SEARCH_ENDPOINT string = resources.outputs.searchEndpoint
output AZURE_SEARCH_SERVICE_NAME string = resources.outputs.searchServiceName
output AZURE_SEARCH_INDEX string = resources.outputs.searchIndexName
output AZURE_FOUNDRY_ENDPOINT string = resources.outputs.foundryEndpoint
output AZURE_FOUNDRY_DEPLOYMENT string = resources.outputs.foundryDeploymentName
