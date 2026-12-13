# plugin-api-manager: Partner API proxy gateway

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Dispatches configured inbound/outbound partner API routes and applies request-processing policies.

## Survey scope

- Checked: 2026-11-10; OrgGem/nocobase-beta, HEAD `ef97a486a689185cc2627f7c6ef98777d19ca85f`.
- Custom package version: `1.0.5`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-api-manager/`.
- State: No working-tree changes reported in this plugin at inspection time.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginApiManagerServer.load` | Registers resources and proxy runtime integration. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-api-manager/src/server/plugin.ts#L281); `src/server/plugin.ts:281` |
| `createApimRouter` | Constructs dispatch for inbound/outbound gateway traffic. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-api-manager/src/server/gateway/router.ts#L68); `src/server/gateway/router.ts:68` |
| `buildOutboundForwardRequest` | Builds the outbound request from configured partner/route inputs. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-api-manager/src/server/services/outbound-pipeline.ts#L49); `src/server/services/outbound-pipeline.ts:49` |

Declared plugin peers: `plugin-crypto-toolkit`. Inspect actual installed versions and load order.

## Test starting point

[src/server/__tests__/gateway-security.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-api-manager/src/server/__tests__/gateway-security.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Trace route authorization, destination validation, payload transformation, timeout/retry and response handling before adapting the forwarding pipeline.

## Related guidance

- [Relevant domain guide](../core/resources.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
