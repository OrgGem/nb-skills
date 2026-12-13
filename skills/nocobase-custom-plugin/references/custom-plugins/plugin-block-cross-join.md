# plugin-block-cross-join: Cross-source joined-data block

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Provides a configurable Flow block and server action that join records from selected collections.

## Survey scope

- Checked: 2026-11-17; OrgGem/nocobase-beta, HEAD `d1de0537e756002c8778c5970611d1c8f8c83220`.
- Custom package version: `0.1.7`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-block-cross-join/`.
- State: No working-tree changes reported in this plugin at inspection time.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginBlockCrossJoinServer.load` | Registers crossJoin:query and its ACL integration. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-block-cross-join/src/server/plugin.ts#L13); `src/server/plugin.ts:13` |
| `crossJoinQuery` | Builds query results and applies source permission handling. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-block-cross-join/src/server/actions/cross-join-query.ts#L118); `src/server/actions/cross-join-query.ts:118` |
| `CrossJoinBlockModel` | Defines the modern-client block model and flows. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-block-cross-join/src/client-v2/CrossJoinBlockModel.tsx#L30); `src/client-v2/CrossJoinBlockModel.tsx:30` |

## Test starting point

[src/server/__tests__/query-integration.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-block-cross-join/src/server/__tests__/query-integration.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Trace permissions for every source, allowed fields, filters and result-size constraints. The HTTP integration test is a useful starting point for observing authorized and denied behavior.

## Related guidance

- [Relevant domain guide](../core/data-sources.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
