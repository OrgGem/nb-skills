# plugin-ai-api: AI API gateway

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Exposes an OpenAI-compatible LLM gateway with configured models, access controls and usage accounting.

## Survey scope

- Checked: 2026-12-13; OrgGem/nocobase-beta, HEAD `8168c73844`.
- Custom package version: `1.1.9`; host baseline: 2.2.52. Recheck independently on use.
- Source root: `packages/plugins/plugin-ai-api/`.
- State: Clean at `8168c73844`; maintenance timers (`gcInterval`, `responseCleanupInterval`) now start on `afterStart` (or if already started) and clear on `beforeStop`/`beforeReload`/`beforeDestroy`/`beforeDisable`/`afterDisable`/`remove`.
- v1 and v2 source entry files are present; HTTP API and v2 settings UI verified on Docker (`1.1.9`).
- Evidence level: source inspection, focused Vitest (`response-store-integration.test.ts`), HTTP API and Playwright UI checks.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginAiApiServer.load` | Wires resources, ACL and file-processing capabilities. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-ai-api/src/server/plugin.ts#L126); `src/server/plugin.ts:126` |
| `createAiLlmRouter` | Constructs the /api/ai-llm/v1 request pipeline. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-ai-api/src/server/routes/router.ts#L54); `src/server/routes/router.ts:54` |
| `FileProcessorService` | Registers and resolves file-content processors. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-ai-api/src/server/services/file-processor.ts#L72); `src/server/services/file-processor.ts:72` |

Declared plugin peers: `@nocobase/plugin-acl`, `@nocobase/plugin-ai`, `@nocobase/plugin-api-keys`. Inspect actual installed versions and load order.

## Test starting point

[src/server/__tests__/billing-reservation.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-ai-api/src/server/__tests__/billing-reservation.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Check authentication, quota reservation/settlement, model selection and request handling independently. Gateway compatibility is not established by an entrypoint alone.

## Related guidance

- [Relevant domain guide](../core/security.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
