# plugin-block-embed-settings: Embedded plugin settings block

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Allows authorized plugin settings pages/tabs to be embedded as configurable blocks inside application pages across legacy v1 (`SchemaComponent`) and modern `client-v2` (`FlowModel`), while preserving role ACL checks.

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-17 at `d1de0537e756`).
- Custom package version: `1.2.22`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-block-embed-settings/`.
- v1 and v2 source entry files are present.
- Evidence level: manifest/source-navigation inspection.

## Main functions and entry points

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginBlockEmbedSettingsServer.load` | Registers server ACL snippet and embedded-settings metadata support. | `src/server/plugin.ts:7` |
| `PluginBlockEmbedSettingsClient.load` | Registers `EmbedSettingsBlockModel` and modern settings menu/tab in `client-v2`. | `src/client-v2/plugin.tsx:7` |
| `embedSettingsBlockSettings` | Legacy v1 `SchemaSettings` definition demonstrating `ACLContext.Provider` forwarding into modal selectors. | `src/client/schemaSettings.ts:41` |

## Test starting point

`packages/plugins/plugin-block-embed-settings/src/client/__tests__/schemaSettings.test.tsx`.

## Adaptation and review notes

Embedded views must never bypass the target plugin's `aclSnippet` or collection permissions. When opening Formily/AntD modals from schema settings in legacy v1, forward `useACLContext()` explicitly so selector options respect the current role.

## Related guidance

- [Client runtimes and ACL context](../client/runtimes.md)
- [Modern client FlowEngine](../client/v2.md)
- [Authentication and ACL](../core/security.md)
