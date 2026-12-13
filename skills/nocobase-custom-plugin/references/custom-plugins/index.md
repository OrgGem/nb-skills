# Custom plugins: editable reference catalog

[Knowledge index](../index.md) | [Function lookup](../symbols.md) | [Ownership rules](../../SKILL.md#ownership-and-permitted-changes)

**Classification: user-owned custom plugin references. These plugins may be updated, tested and fixed within the assigned task.** Their presence in this catalog does not authorize unrelated changes to every example. Preserve concurrent edits and check applicable repository instructions before working on a plugin.

**NocoBase core and official/base plugins are read-only and must not be modified or upgraded by this skill.** Read those sources to understand contracts; implement supported extensions in custom code. The [base-plugin catalog](../base-plugins/index.md) is a separate category. Skill knowledge pages about either category may be refreshed with evidence.

## Choose a reference by capability

| Custom plugin | Purpose / when to inspect | Package version (2026-11-29) |
| --- | --- | --- |
| [plugin-agent-orchestrator](plugin-agent-orchestrator.md) | AI agent execution monitoring, governance, usage accounting, Skill Hub and memory integration | 1.2.6 |
| [plugin-ai-api](plugin-ai-api.md) | AI API gateway, model routing, quota and usage accounting | 1.1.7 |
| [plugin-custom-llm](plugin-custom-llm.md) | Custom LLM & embedding provider built against `@nocobase/plugin-ai` 2.2.x (host now 2.2.52) | 1.4.24 |
| [plugin-skill-registry](plugin-skill-registry.md) | Immutable SHA-256/Ed25519 skill artifact catalog, provider export grants and public rate limiting | 0.2.11 (0.2.13 uncommitted) |
| [plugin-workflow-git-review](plugin-workflow-git-review.md) | Dual-runtime custom workflow instructions, approval task type and collection metadata registration | 1.0.10 (1.0.11 uncommitted) |
| [plugin-data-source-mssql](plugin-data-source-mssql.md) | External MSSQL `SequelizeDataSource` connector and selective collection loading | 2.0.16 |
| [plugin-block-embed-settings](plugin-block-embed-settings.md) | Embedded plugin settings block (`FlowModel` + legacy `SchemaSettings` with `ACLContext` preservation) | 1.2.22 |
| [plugin-api-manager](plugin-api-manager.md) | Configurable inbound/outbound API proxy routes and payload processing | 1.0.5 |
| [plugin-oidc-auth](plugin-oidc-auth.md) | OIDC login integration and account mapping | 1.0.6 |
| [plugin-idp-oidc-client-manager](plugin-idp-oidc-client-manager.md) | Client registration management for NocoBase's OIDC provider integration | 1.0.2 |
| [plugin-file-search](plugin-file-search.md) | File indexing/retrieval with source-access constraints | 2.1.20 |
| [plugin-user-memory](plugin-user-memory.md) | Persistent user memory derived from conversation context | 1.0.14 |
| [plugin-router-configuration](plugin-router-configuration.md) | Configurable route aliases and readable paths | 1.0.5 |
| [plugin-antd-style-theme](plugin-antd-style-theme.md) | Component styling, theme configuration and UI model extension | 1.0.19 |
| [plugin-block-cross-join](plugin-block-cross-join.md) | Configurable joins across collections/data sources and result display | 0.1.7 |

Workflow-backed plugins without a card (`plugin-workflow-file-ocr`, `plugin-workflow-knowledge-base`, `plugin-data-cloner`, `plugin-workflow-portainer`, `plugin-workflow-build-guide`) are indexed by pattern in [pipelines and queues → reference implementations](../development/pipelines-and-queues.md#reference-implementations).

## How to use a card

If the plugin name is known, open its card directly; this catalog does not need to be loaded first. Choose one relevant example initially and add others only to resolve a specific gap. Do not load all fifteen cards because they are listed here.

Read its purpose and source-navigation points, then inspect the exact implementation and consumer needed by the task. Use small patterns rather than copying a whole plugin. Function descriptions are initial navigation summaries, not complete API contracts or a security/runtime endorsement.

The survey is tied to this OrgGem workspace, not a universal built-in NocoBase catalog. Recheck independent plugin versions, source state and installed dependencies. Both root client shims were present for the listed packages during the survey; that is not proof of v1/v2 feature parity. A modified working-tree file is not accurately represented by a permalink to HEAD.

Each card records the source root, key functions/registration points, a relevant test and limitations. Knowledge pages can be corrected automatically under [maintenance rules](../maintenance/index.md); actual plugin-code changes remain scoped to the task. Add a new card when a verified example improves retrieval, then update this catalog and function lookup as appropriate.
