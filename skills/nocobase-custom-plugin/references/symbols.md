# Function lookup

[Knowledge index](index.md)

Search an exact function name or owner. This index routes to the topic explanation; topic tables link to source definitions. It is a selected function map, not an exhaustive API inventory.

| Function | Topic |
| --- | --- |
| `ACL.allow` | [Authentication and action authorization](core/security.md#main-functions) |
| `ACL.can` | [Authentication and action authorization](core/security.md#main-functions) |
| `ACL.define` | [Authentication and action authorization](core/security.md#main-functions) |
| `ACL.registerSnippet` | [Authentication and action authorization](core/security.md#main-functions) |
| `Application.addComponents` | [Legacy client v1 registries](client/v1.md#main-functions) |
| `Application.getComponent` | [Legacy client v1 registries](client/v1.md#main-functions) |
| `AuthManager.get` | [Authentication and action authorization](core/security.md#main-functions) |
| `AuthManager.registerTypes` | [Authentication and action authorization](core/security.md#main-functions) |
| `ClientAIManager.registerLLMProvider` | [AI providers, tools, and skill systems](base-plugins/ai-and-skills.md#main-upstream-extension-points-read-only-corebase) |
| `DataSourceManager.add` | [Data-source manager and request routing](core/data-sources.md#main-functions) |
| `DataSourceManager.buildDataSourceByType` | [Data-source manager and request routing](core/data-sources.md#main-functions) |
| `DataSourceManager.get` | [Data-source manager and request routing](core/data-sources.md#main-functions) |
| `DataSourceManager.middleware` | [Data-source manager and request routing](core/data-sources.md#main-functions) |
| `DataSourceManager.registerDataSourceType` | [Data-source manager and request routing](core/data-sources.md#main-functions) |
| `DataSourceManager.use` | [Data-source manager and request routing](core/data-sources.md#main-functions) |
| `Database.getCollection` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `Database.getRepository` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `Database.registerRepositories` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `DefaultSkillsManager.registerSkills` | [AI providers, tools, and skill systems](base-plugins/ai-and-skills.md#main-upstream-extension-points-read-only-corebase) |
| `DefaultToolsManager.registerTools` | [AI providers, tools, and skill systems](base-plugins/ai-and-skills.md#main-upstream-extension-points-read-only-corebase) |
| `FileManager.getFileStream` | [File manager and storage extension](base-plugins/files.md#main-functions) |
| `FileManager.getFileURL` | [File manager and storage extension](base-plugins/files.md#main-functions) |
| `FileManager.registerFileAccessAuthorizer` | [File manager and storage extension](base-plugins/files.md#main-functions) |
| `FileManager.registerStorageType` | [File manager and storage extension](base-plugins/files.md#main-functions) |
| `FlowEngine.getModelClass` | [Modern client and FlowEngine](client/v2.md#main-functions) |
| `FlowEngine.registerModelLoaders` | [Modern client and FlowEngine](client/v2.md#main-functions) |
| `FlowEngine.registerModels` | [Modern client and FlowEngine](client/v2.md#main-functions) |
| `FlowEngine.replaceModel` | [Modern client and FlowEngine](client/v2.md#main-functions) |
| `FlowModel.define` | [Modern client and FlowEngine](client/v2.md#main-functions) |
| `FlowModel.getFlow` | [Modern client and FlowEngine](client/v2.md#main-functions) |
| `FlowModel.registerFlow` | [Modern client and FlowEngine](client/v2.md#main-functions) |
| `Repository.create` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `Repository.destroy` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `Repository.find` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `Repository.findOne` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `Repository.update` | [Collections, repositories and data evolution](core/database.md#main-functions) |
| `ResourceManager.define` | [Resources, actions and middleware](core/resources.md#main-functions) |
| `ResourceManager.getAction` | [Resources, actions and middleware](core/resources.md#main-functions) |
| `ResourceManager.registerActionHandlers` | [Resources, actions and middleware](core/resources.md#main-functions) |
| `ResourceManager.registerPreActionHandler` | [Resources, actions and middleware](core/resources.md#main-functions) |
| `ResourceManager.use` | [Resources, actions and middleware](core/resources.md#main-functions) |
| `SchemaInitializerManager.addItem` | [Legacy client v1 registries](client/v1.md#main-functions) |
| `SchemaSettingsManager.addItem` | [Legacy client v1 registries](client/v1.md#main-functions) |
| `ServerAIManager.registerLLMProvider` | [AI providers, tools, and skill systems](base-plugins/ai-and-skills.md#main-upstream-extension-points-read-only-corebase) |
| `ServerToolsManager.registerTools` | [AI providers, tools, and skill systems](base-plugins/ai-and-skills.md#main-upstream-extension-points-read-only-corebase) |
| `WorkflowClientV2.registerInstruction` | [Workflow extension registries](base-plugins/workflow.md#main-functions) |
| `WorkflowClientV2.registerTaskType` | [Workflow extension registries](base-plugins/workflow.md#main-functions) |
| `WorkflowClientV2.registerTrigger` | [Workflow extension registries](base-plugins/workflow.md#main-functions) |
| `WorkflowServer.registerInstruction` | [Workflow extension registries](base-plugins/workflow.md#main-functions) |
| `WorkflowServer.registerTrigger` | [Workflow extension registries](base-plugins/workflow.md#main-functions) |
| `WorkflowServer.resume` | [Pipelines, queues and todos](development/pipelines-and-queues.md#server-contracts-nocobaseplugin-workflow) |
| `WorkflowServer.trigger` | [Pipelines, queues and todos](development/pipelines-and-queues.md#server-contracts-nocobaseplugin-workflow) |
| `WorkflowServer.updateTaskStatsByWorkflow` / `WorkflowServer.registerTaskStatsProvider` | [Pipelines, queues and todos](development/pipelines-and-queues.md#workflow-todos) |
| `WorkflowServer.execute` / `WorkflowServer.start` / `WorkflowServer.recover` | [Pipelines, queues and todos](development/pipelines-and-queues.md#example-long-running-step) |
| `Processor.saveJob` / `Processor.exit` / `Processor.isInstructionSync` | [Pipelines, queues and todos](development/pipelines-and-queues.md#server-contracts-nocobaseplugin-workflow) |
| `EventQueue.subscribe` / `EventQueue.publish` | [Pipelines, queues and todos](development/pipelines-and-queues.md#when-a-private-queue-is-still-correct) |

## Custom plugin functions and entry points

These belong to [editable custom references](custom-plugins/index.md), not protected core/base packages.

| Custom plugin | Symbol / class | Details |
| --- | --- | --- |
| `plugin-agent-orchestrator` | `PluginAgentOrchestratorServer.load` | [reference](custom-plugins/plugin-agent-orchestrator.md#main-functions-and-entry-points) |
| `plugin-agent-orchestrator` | `LoopWorkerService` | [reference](custom-plugins/plugin-agent-orchestrator.md#main-functions-and-entry-points) |
| `plugin-agent-orchestrator` | `PluginAgentOrchestratorClient.load` | [reference](custom-plugins/plugin-agent-orchestrator.md#main-functions-and-entry-points) |
| `plugin-ai-api` | `PluginAiApiServer.load` | [reference](custom-plugins/plugin-ai-api.md#main-functions-and-entry-points) |
| `plugin-ai-api` | `createAiLlmRouter` | [reference](custom-plugins/plugin-ai-api.md#main-functions-and-entry-points) |
| `plugin-ai-api` | `FileProcessorService` | [reference](custom-plugins/plugin-ai-api.md#main-functions-and-entry-points) |
| `plugin-custom-llm` | `PluginCustomLLMServer.load` | [reference](custom-plugins/plugin-custom-llm.md#main-functions-and-entry-points) |
| `plugin-custom-llm` | `CustomLLMProvider` | [reference](custom-plugins/plugin-custom-llm.md#main-functions-and-entry-points) |
| `plugin-custom-llm` | `ProviderSettingsForm` | [reference](custom-plugins/plugin-custom-llm.md#main-functions-and-entry-points) |
| `plugin-skill-registry` | `PluginSkillRegistryServer.load` | [reference](custom-plugins/plugin-skill-registry.md#main-functions-and-entry-points) |
| `plugin-skill-registry` | `PublishService` | [reference](custom-plugins/plugin-skill-registry.md#main-functions-and-entry-points) |
| `plugin-skill-registry` | `CatalogService` | [reference](custom-plugins/plugin-skill-registry.md#main-functions-and-entry-points) |
| `plugin-workflow-git-review` | `PluginWorkflowGitReviewServer.load` | [reference](custom-plugins/plugin-workflow-git-review.md#main-functions-and-entry-points) |
| `plugin-workflow-git-review` | `PluginWorkflowGitReviewClientV2.load` | [reference](custom-plugins/plugin-workflow-git-review.md#main-functions-and-entry-points) |
| `plugin-workflow-git-review` | `PluginWorkflowGitReviewClient.load` | [reference](custom-plugins/plugin-workflow-git-review.md#main-functions-and-entry-points) |
| `plugin-data-source-mssql` | `PluginDataSourceMssqlServer.load` | [reference](custom-plugins/plugin-data-source-mssql.md#main-functions-and-entry-points) |
| `plugin-data-source-mssql` | `MssqlExternalDataSource` | [reference](custom-plugins/plugin-data-source-mssql.md#main-functions-and-entry-points) |
| `plugin-data-source-mssql` | `PluginDataSourceMssqlClient.load` | [reference](custom-plugins/plugin-data-source-mssql.md#main-functions-and-entry-points) |
| `plugin-block-embed-settings` | `PluginBlockEmbedSettingsServer.load` | [reference](custom-plugins/plugin-block-embed-settings.md#main-functions-and-entry-points) |
| `plugin-block-embed-settings` | `PluginBlockEmbedSettingsClient.load` | [reference](custom-plugins/plugin-block-embed-settings.md#main-functions-and-entry-points) |
| `plugin-block-embed-settings` | `embedSettingsBlockSettings` | [reference](custom-plugins/plugin-block-embed-settings.md#main-functions-and-entry-points) |
| `plugin-api-manager` | `PluginApiManagerServer.load` | [reference](custom-plugins/plugin-api-manager.md#main-functions-and-entry-points) |
| `plugin-api-manager` | `createApimRouter` | [reference](custom-plugins/plugin-api-manager.md#main-functions-and-entry-points) |
| `plugin-api-manager` | `buildOutboundForwardRequest` | [reference](custom-plugins/plugin-api-manager.md#main-functions-and-entry-points) |
| `plugin-oidc-auth` | `PluginOIDCServer.load` | [reference](custom-plugins/plugin-oidc-auth.md#main-functions-and-entry-points) |
| `plugin-oidc-auth` | `OIDCAuth` | [reference](custom-plugins/plugin-oidc-auth.md#main-functions-and-entry-points) |
| `plugin-oidc-auth` | `consumeTransaction` | [reference](custom-plugins/plugin-oidc-auth.md#main-functions-and-entry-points) |
| `plugin-idp-oidc-client-manager` | `PluginIdpOidcClientManagerServer.load` | [reference](custom-plugins/plugin-idp-oidc-client-manager.md#main-functions-and-entry-points) |
| `plugin-idp-oidc-client-manager` | `DatabaseOidcClientResolver` | [reference](custom-plugins/plugin-idp-oidc-client-manager.md#main-functions-and-entry-points) |
| `plugin-idp-oidc-client-manager` | `createManagedResourceGuard` | [reference](custom-plugins/plugin-idp-oidc-client-manager.md#main-functions-and-entry-points) |
| `plugin-file-search` | `PluginFileSearchServer.load` | [reference](custom-plugins/plugin-file-search.md#main-functions-and-entry-points) |
| `plugin-file-search` | `registerFileSearchAiTool` | [reference](custom-plugins/plugin-file-search.md#main-functions-and-entry-points) |
| `plugin-file-search` | `DocumentIndexer` | [reference](custom-plugins/plugin-file-search.md#main-functions-and-entry-points) |
| `plugin-user-memory` | `PluginUserMemoryServer.load` | [reference](custom-plugins/plugin-user-memory.md#main-functions-and-entry-points) |
| `plugin-user-memory` | `MemoryInjector` | [reference](custom-plugins/plugin-user-memory.md#main-functions-and-entry-points) |
| `plugin-user-memory` | `ConversationExtractor` | [reference](custom-plugins/plugin-user-memory.md#main-functions-and-entry-points) |
| `plugin-router-configuration` | `PluginRouterConfigurationServer.load` | [reference](custom-plugins/plugin-router-configuration.md#main-functions-and-entry-points) |
| `plugin-router-configuration` | `installFriendlyPathAliases` | [reference](custom-plugins/plugin-router-configuration.md#main-functions-and-entry-points) |
| `plugin-router-configuration` | `RouterConfigManagerView` | [reference](custom-plugins/plugin-router-configuration.md#main-functions-and-entry-points) |
| `plugin-antd-style-theme` | `PluginAntdStyleThemeServer.load` | [reference](custom-plugins/plugin-antd-style-theme.md#main-functions-and-entry-points) |
| `plugin-antd-style-theme` | `installThemeRuntime` | [reference](custom-plugins/plugin-antd-style-theme.md#main-functions-and-entry-points) |
| `plugin-antd-style-theme` | `updateUserTheme` | [reference](custom-plugins/plugin-antd-style-theme.md#main-functions-and-entry-points) |
| `plugin-block-cross-join` | `PluginBlockCrossJoinServer.load` | [reference](custom-plugins/plugin-block-cross-join.md#main-functions-and-entry-points) |
| `plugin-block-cross-join` | `crossJoinQuery` | [reference](custom-plugins/plugin-block-cross-join.md#main-functions-and-entry-points) |
| `plugin-block-cross-join` | `CrossJoinBlockModel` | [reference](custom-plugins/plugin-block-cross-join.md#main-functions-and-entry-points) |
