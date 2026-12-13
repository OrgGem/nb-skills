# plugin-skill-registry: Immutable skill catalog and artifact registry

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Publishes versioned, SHA-256-verified (and optionally Ed25519-signed) skill ZIP artifacts imported from Skill Hub or Git Manager, exposes opt-in rate-limited anonymous catalog/download endpoints, and bridges local installations into `plugin-agent-orchestrator`.

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-17 at `d1de0537e756`).
- Custom package version: `0.2.11` at HEAD (`0.2.13` in uncommitted working tree); host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-skill-registry/`.
- v1 and v2 source entry files are present.
- Evidence level: manifest/source-navigation inspection.

## Main functions and entry points

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginSkillRegistryServer.load` | Registers collections, ACL snippets, request/mutation policies, public rate limiter, source providers and maintenance ticks. | `src/server/plugin.ts:141` (HEAD; `:173` in working tree) |
| `PublishService` | Validates candidates, builds deterministic ZIP artifacts, signs manifests and persists immutable `skillRegistryVersions`. | `src/server/services/publish-service.ts:47` |
| `CatalogService` | Serves cursor-paginated public catalog queries (`list`, `get`, `versions`, `metadata`) with ETag support. | `src/server/services/catalog-service.ts:93` |

Declared optional plugin peers: `plugin-agent-orchestrator`, `plugin-git-manager`.

## Test starting point

`packages/plugins/plugin-skill-registry/src/server/__tests__/plugin-integration.test.ts` and `src/server/__tests__/public-contracts.test.ts`.

## Adaptation and review notes

Preserve provider-owned export opt-in (`registryExportEnabled=true` on `skillDefinitions` or `gitRepositories`), fail-closed distributed readiness checks (`SKILL_REGISTRY_STORAGE_SHARED`, shared `LOCK_ADAPTER_DEFAULT`), and immutable published versions (yank rather than mutate).

## Related guidance

- [AI providers, tools, and skill systems](../base-plugins/ai-and-skills.md)
- [Authentication and ACL](../core/security.md)
- [Resources and middleware](../core/resources.md)
