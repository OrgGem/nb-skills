# plugin-user-memory: Persistent user memory

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Injects per-user memory and prepares conversation summarization through the AI run lifecycle.

## Survey scope

- Checked: 2026-12-13; OrgGem/nocobase-beta, HEAD `8168c73844`.
- Custom package version: `1.0.15`; host baseline: 2.2.52. Recheck independently on use.
- Source root: `packages/plugins/plugin-user-memory/`.
- State: Clean at `8168c73844`; cron job cleanup is wired to `beforeStop`/`beforeReload`/`beforeDestroy`/`beforeDisable`/`afterDisable`/`remove` with `cronJobManager.removeJob()` and `db.closed()` guards.
- v1 and v2 source entry files are present; HTTP and v1/v2 Playwright settings rendering verified on Docker (`1.0.15`).
- Evidence level: source inspection, focused Vitest (`cron-lifecycle.test.ts`, `db-sync-race-guard.test.ts`), HTTP API and Playwright UI checks.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginUserMemoryServer.load` | Installs plugin resources/runtime-hook integration; inspect registerRuntimeHooks in this file. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-user-memory/src/server/plugin.ts#L52); `src/server/plugin.ts:52` |
| `MemoryInjector` | Owns memory injection; inspect register for hook installation. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-user-memory/src/server/services/memory-injector.ts#L29); `src/server/services/memory-injector.ts:29` |
| `ConversationExtractor` | Extracts conversation context; inspect formatForSummarization for formatting behavior. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-user-memory/src/server/services/conversation-extractor.ts#L36); `src/server/services/conversation-extractor.ts:36` |

Declared plugin peers: `@nocobase/plugin-ai`. Inspect actual installed versions and load order.

## Test starting point

[src/server/__tests__/cron-lifecycle.test.ts](https://github.com/OrgGem/nocobase-beta/blob/8168c73844/packages/plugins/plugin-user-memory/src/server/__tests__/cron-lifecycle.test.ts) and [src/server/__tests__/memory-cap.test.ts](https://github.com/OrgGem/nocobase-beta/blob/8168c73844/packages/plugins/plugin-user-memory/src/server/__tests__/memory-cap.test.ts). Read the setup and assertions to determine their actual coverage.

## Adaptation and review notes

Check user isolation, retention/size limits, injection order and extraction boundaries. Do not copy runtime hooks without checking the installed AI plugin contract.

## Related guidance

- [Relevant domain guide](../core/architecture.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
