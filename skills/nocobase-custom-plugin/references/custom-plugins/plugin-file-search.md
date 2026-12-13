# plugin-file-search: File indexing and retrieval

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Indexes uploaded-file content and exposes file search to AI tooling.

## Survey scope

- Checked: 2026-11-17; OrgGem/nocobase-beta, HEAD `d1de0537e756002c8778c5970611d1c8f8c83220`.
- Custom package version: `2.1.20`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-file-search/`.
- State: No working-tree changes reported in this plugin at inspection time.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginFileSearchServer.load` | Registers actions/resources and AI-tool integration. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-file-search/src/server/plugin.ts#L20); `src/server/plugin.ts:20` |
| `registerFileSearchAiTool` | Connects the search capability to the AI tool manager. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-file-search/src/server/ai-tools.ts#L16); `src/server/ai-tools.ts:16` |
| `DocumentIndexer` | Owns document indexing behavior. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-file-search/src/server/services/document-indexer.ts#L8); `src/server/services/document-indexer.ts:8` |

Declared plugin peers: `@nocobase/plugin-ai`, `@nocobase/plugin-file-manager`, `plugin-cluster-manager`, `plugin-document-parser`. Inspect actual installed versions and load order.

## Test starting point

[src/server/__tests__/ai-tool-integration.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-file-search/src/server/__tests__/ai-tool-integration.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Inspect accessible-file filtering, indexing job lifecycle and returned search evidence. A tool registration test alone does not prove retrieval accuracy or external index-service readiness.

## Related guidance

- [Relevant domain guide](../base-plugins/files.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
