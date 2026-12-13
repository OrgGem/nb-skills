# plugin-oidc-auth: OIDC login integration

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Registers an OIDC authentication type and implements sign-in callback and transaction-state handling.

## Survey scope

- Checked: 2026-11-17; OrgGem/nocobase-beta, HEAD `d1de0537e756002c8778c5970611d1c8f8c83220`.
- Custom package version: `1.0.6`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-oidc-auth/`.
- State: No working-tree changes reported in this plugin at inspection time.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginOIDCServer.load` | Registers the auth type and related resources. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-oidc-auth/src/server/plugin.ts#L9); `src/server/plugin.ts:9` |
| `OIDCAuth` | Implements the custom authentication flow. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-oidc-auth/src/server/oidc-auth.ts#L95); `src/server/oidc-auth.ts:95` |
| `consumeTransaction` | Consumes short-lived OIDC transaction state; inspect the paired storeTransaction implementation. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-oidc-auth/src/server/security.ts#L86); `src/server/security.ts:86` |

Declared plugin peers: `@nocobase/plugin-auth`. Inspect actual installed versions and load order.

## Test starting point

[src/server/__tests__/security.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-oidc-auth/src/server/__tests__/security.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Check state/nonce/PKCE lifecycle, account mapping and callback validation against actual code/tests. Do not modify the base auth or IdP plugins to fix this custom integration.

## Related guidance

- [Relevant domain guide](../core/security.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
