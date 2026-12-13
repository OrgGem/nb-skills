# plugin-antd-style-theme: Ant Design theme configuration

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Persists theme settings and applies the selected theme through the client runtime.

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-10 at `ef97a486a689`).
- Custom package version: `1.0.19`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-antd-style-theme/`.
- State: No working-tree changes reported in this plugin at inspection time.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginAntdStyleThemeServer.load` | Registers user-theme actions/resources. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-antd-style-theme/src/server/plugin.ts#L51); current `src/server/plugin.ts:105` |
| `installThemeRuntime` | Installs the client theme runtime. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-antd-style-theme/src/client-v2/runtime/installThemeRuntime.tsx#L7); `src/client-v2/runtime/installThemeRuntime.tsx:7` |
| `updateUserTheme` | Persists the selected user theme via the theme API. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-antd-style-theme/src/client-v2/themeApi.ts#L80); current `src/client-v2/themeApi.ts:108` |

## Test starting point

[src/client-v2/__tests__/themeApi.test.ts](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/plugins/plugin-antd-style-theme/src/client-v2/__tests__/themeApi.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Useful for studying theme persistence and model/component integration. Audit transitive v1 imports, response envelopes and lifecycle cleanup; do not endorse every pattern in this plugin by copying it.

## Related guidance

- [Relevant domain guide](../client/v2.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
