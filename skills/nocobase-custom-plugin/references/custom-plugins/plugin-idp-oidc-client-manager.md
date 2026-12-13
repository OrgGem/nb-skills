# plugin-idp-oidc-client-manager: Managed OIDC client registrations

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Stores managed OAuth/OIDC clients and connects client resolution and resource access to the IdP integration.

## Survey scope

- Checked: 2026-11-17; OrgGem/nocobase-beta, HEAD `d1de0537e756002c8778c5970611d1c8f8c83220`.
- Custom package version: `1.0.2`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-idp-oidc-client-manager/`.
- State: No working-tree changes reported in this plugin at inspection time.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginIdpOidcClientManagerServer.load` | Registers client-resolution integration and resources. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-idp-oidc-client-manager/src/server/plugin.ts#L28); `src/server/plugin.ts:28` |
| `DatabaseOidcClientResolver` | Resolves configured clients from stored data. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-idp-oidc-client-manager/src/server/client-service.ts#L134); `src/server/client-service.ts:134` |
| `createManagedResourceGuard` | Creates authorization guards for managed resources. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-idp-oidc-client-manager/src/server/resource-auth.ts#L13); `src/server/resource-auth.ts:13` |

Declared plugin peers: `@nocobase/plugin-idp-oauth`. Inspect actual installed versions and load order.

## Test starting point

[src/server/__tests__/client-service.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-idp-oidc-client-manager/src/server/__tests__/client-service.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Distinguish this custom client manager from the protected upstream identity-provider implementation. Check redirect/client configuration, secret exposure and resource ownership.

## Related guidance

- [Relevant domain guide](../core/security.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
