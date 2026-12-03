// Resource-group-scoped resources for Fernhollow Help.
// Managed identity is used for the Function's storage. The asset API uses a function key,
// which Copilot Studio stores in the custom connector's connection (see the threat model).

param location string
param tags object
param principalId string
@allowed([ 'free', 'payg' ])
param deploymentProfile string
@allowed([ 'free', 'basic', 'standard' ])
param searchSku string
param existingSearchEndpoint string
param existingFoundryEndpoint string
param chatModelName string
param chatModelVersion string
param chatModelCapacity int
param budgetAmount int
param budgetContactEmail string

@description('First day of the current month, used as the budget start date.')
param budgetStartDate string = utcNow('yyyy-MM-01')

var token = toLower(uniqueString(subscription().id, resourceGroup().id, location))
var isPayg = deploymentProfile == 'payg'
var deploySearch = empty(existingSearchEndpoint)
var deployFoundry = isPayg && empty(existingFoundryEndpoint)
var searchIndexName = 'fernhollow-policies'
var deploymentContainer = 'app-package'

// ---------- Monitoring ----------
resource logs 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'log-${token}'
  location: location
  tags: tags
  properties: {
    sku: { name: 'PerGB2018' }
    retentionInDays: 30
  }
}

resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: 'appi-${token}'
  location: location
  tags: tags
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logs.id
  }
}

// ---------- Storage for the Function (identity-based, no shared keys) ----------
resource storage 'Microsoft.Storage/storageAccounts@2023-05-01' = {
  name: 'st${token}'
  location: location
  tags: tags
  kind: 'StorageV2'
  sku: { name: 'Standard_LRS' }
  properties: {
    allowBlobPublicAccess: false
    allowSharedKeyAccess: false
    minimumTlsVersion: 'TLS1_2'
    supportsHttpsTrafficOnly: true
  }
}

resource blobService 'Microsoft.Storage/storageAccounts/blobServices@2023-05-01' = {
  parent: storage
  name: 'default'
}

resource packageContainer 'Microsoft.Storage/storageAccounts/blobServices/containers@2023-05-01' = {
  parent: blobService
  name: deploymentContainer
}

// ---------- Function app: Flex Consumption ----------
resource plan 'Microsoft.Web/serverfarms@2024-04-01' = {
  name: 'plan-${token}'
  location: location
  tags: tags
  kind: 'functionapp'
  sku: {
    name: 'FC1'
    tier: 'FlexConsumption'
  }
  properties: {
    reserved: true
  }
}

resource functionApp 'Microsoft.Web/sites@2024-04-01' = {
  name: 'func-${token}'
  location: location
  tags: union(tags, { 'azd-service-name': 'assetapi' })
  kind: 'functionapp,linux'
  identity: { type: 'SystemAssigned' }
  properties: {
    serverFarmId: plan.id
    httpsOnly: true
    functionAppConfig: {
      deployment: {
        storage: {
          type: 'blobContainer'
          value: '${storage.properties.primaryEndpoints.blob}${deploymentContainer}'
          authentication: { type: 'SystemAssignedIdentity' }
        }
      }
      scaleAndConcurrency: {
        maximumInstanceCount: 40
        instanceMemoryMB: 2048
      }
      runtime: {
        name: 'python'
        version: '3.11'
      }
    }
    siteConfig: {
      minTlsVersion: '1.2'
      ftpsState: 'Disabled'
      appSettings: [
        { name: 'AzureWebJobsStorage__accountName', value: storage.name }
        { name: 'AzureWebJobsStorage__credential', value: 'managedidentity' }
        { name: 'APPLICATIONINSIGHTS_CONNECTION_STRING', value: appInsights.properties.ConnectionString }
      ]
    }
  }
  dependsOn: [ packageContainer ]
}

// Storage Blob Data Owner for the Function's identity (deployment package and host storage)
resource funcStorageRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(storage.id, functionApp.id, 'b7e6dc6d-f1e8-4753-8033-0f276bb0955b')
  scope: storage
  properties: {
    principalId: functionApp.identity.principalId
    principalType: 'ServicePrincipal'
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', 'b7e6dc6d-f1e8-4753-8033-0f276bb0955b')
  }
}

// ---------- Azure AI Search ----------
resource search 'Microsoft.Search/searchServices@2023-11-01' = if (deploySearch) {
  name: 'srch-${token}'
  location: location
  tags: tags
  sku: { name: searchSku }
  properties: {
    replicaCount: 1
    partitionCount: 1
    hostingMode: 'default'
    // Entra ID for the index upload; API keys stay on because the Copilot Studio
    // Azure AI Search knowledge connection is set up with a key in module 11.
    authOptions: {
      aadOrApiKey: { aadAuthFailureMode: 'http401WithBearerChallenge' }
    }
  }
}

// The person running azd can create the index and upload documents (postprovision hook).
resource searchIndexDataContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (deploySearch && !empty(principalId)) {
  name: guid(search.id, principalId, '8ebe5a00-799e-43f5-93ac-243d3dce84a7')
  scope: search
  properties: {
    principalId: principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '8ebe5a00-799e-43f5-93ac-243d3dce84a7')
  }
}

resource searchServiceContributor 'Microsoft.Authorization/roleAssignments@2022-04-01' = if (deploySearch && !empty(principalId)) {
  name: guid(search.id, principalId, '7ca78c08-252a-4471-8644-bb5ff32d4ba0')
  scope: search
  properties: {
    principalId: principalId
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', '7ca78c08-252a-4471-8644-bb5ff32d4ba0')
  }
}

// ---------- payg only: Microsoft Foundry model for prompts ----------
resource foundry 'Microsoft.CognitiveServices/accounts@2024-10-01' = if (deployFoundry) {
  name: 'aif-${token}'
  location: location
  tags: tags
  kind: 'AIServices'
  sku: { name: 'S0' }
  properties: {
    customSubDomainName: 'aif-${token}'
    publicNetworkAccess: 'Enabled'
    disableLocalAuth: false // Copilot Studio "bring your own model" for prompts connects with a key (module 11)
  }
}

resource chatDeployment 'Microsoft.CognitiveServices/accounts/deployments@2024-10-01' = if (deployFoundry) {
  parent: foundry
  name: replace(chatModelName, '.', '-')
  sku: {
    name: 'GlobalStandard'
    capacity: chatModelCapacity
  }
  properties: {
    model: {
      format: 'OpenAI'
      name: chatModelName
      version: chatModelVersion
    }
  }
}

// ---------- payg only: budget alert ----------
resource budget 'Microsoft.Consumption/budgets@2023-11-01' = if (isPayg && !empty(budgetContactEmail)) {
  name: 'budget-${token}'
  properties: {
    category: 'Cost'
    amount: budgetAmount
    timeGrain: 'Monthly'
    timePeriod: { startDate: budgetStartDate }
    notifications: {
      actual80: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 80
        thresholdType: 'Actual'
        contactEmails: [ budgetContactEmail ]
      }
      forecast100: {
        enabled: true
        operator: 'GreaterThanOrEqualTo'
        threshold: 100
        thresholdType: 'Forecasted'
        contactEmails: [ budgetContactEmail ]
      }
    }
  }
}

output assetApiBaseUrl string = 'https://${functionApp.properties.defaultHostName}/api'
output functionAppName string = functionApp.name
output searchEndpoint string = deploySearch ? 'https://${search.name}.search.windows.net' : existingSearchEndpoint
output searchServiceName string = deploySearch ? search.name : ''
output searchIndexName string = searchIndexName
output foundryEndpoint string = deployFoundry ? foundry!.properties.endpoint : existingFoundryEndpoint
output foundryDeploymentName string = deployFoundry ? chatDeployment.name : ''
