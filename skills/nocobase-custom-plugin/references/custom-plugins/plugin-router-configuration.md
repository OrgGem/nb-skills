# plugin-router-configuration: Friendly route aliases

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Manages desktop route names/path aliases and installs alias-aware client routing.

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-17 at `d1de0537e756`).
- Custom package version: `1.0.5`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-router-configuration/`.
- State: No working-tree changes reported in this plugin at inspection time.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginRouterConfigurationServer.load` | Registers ACL and alias actions; inspect registerPathAliasActions in this file. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-router-configuration/src/server/plugin.ts#L137); current `src/server/plugin.ts:150` |
| `installFriendlyPathAliases` | Installs alias handling in the modern routing runtime. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-router-configuration/src/client-v2/pathAliasRuntime.ts#L651); `src/client-v2/pathAliasRuntime.ts:651` |
| `RouterConfigManagerView` | Loads and edits route configuration. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-router-configuration/src/client-v2/RouterConfigManager.tsx#L93); `src/client-v2/RouterConfigManager.tsx:93` |

## Test starting point

[src/client-v2/__tests__/pathAliasRuntime.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-router-configuration/src/client-v2/__tests__/pathAliasRuntime.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Check nested paths, navigation/reload behavior and existing saved routes in each supported client. Preserve route identity while changing readable aliases.

## Related guidance

- [Relevant domain guide](../client/runtimes.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
