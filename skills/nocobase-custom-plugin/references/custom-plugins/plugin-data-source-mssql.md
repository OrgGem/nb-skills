# plugin-data-source-mssql: External Microsoft SQL Server data source

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Registers an external MSSQL (`SequelizeDataSource`) connector with schema discovery, selective table introspection/loading and client configuration forms.

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-17 at `d1de0537e756`).
- Custom package version: `2.0.16`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-data-source-mssql/`.
- v1 and v2 source entry files are present.
- Evidence level: manifest/source-navigation inspection.

## Main functions and entry points

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginDataSourceMssqlServer.beforeLoad` | Registers the `mssql` data-source type (`factory.register('mssql', …)`). | `src/server/plugin.ts:33` |
| `PluginDataSourceMssqlServer.load` | Registers table-discovery actions (`dataSources:readTables`, `dataSources:loadTables`) and lifecycle hooks. | `src/server/plugin.ts:160` |
| `MssqlExternalDataSource` | Implements `SequelizeDataSource` connection lifecycle and selective collection loading (`load`). | `src/server/data-source/MssqlExternalDataSource.ts:315` |
| `PluginDataSourceMssqlClient.load` | Registers the modern-client (`client-v2`) data-source type and `MssqlConfigForm`. | `src/client-v2/plugin.tsx:38` |

Declared plugin peers: `@nocobase/data-source-manager`, `@nocobase/plugin-data-source-manager`.

## Test starting point

`packages/plugins/plugin-data-source-mssql/src/server/__tests__/mssql-selected-collections.test.ts` and `src/server/__tests__/mssql-read-tables-lifecycle.test.ts`.

## Adaptation and review notes

Avoid introspecting every table in large enterprise schemas during startup or reload when only selected collections are enabled. Keep connection-test actions ACL-guarded and avoid leaking raw credentials in responses.

## Related guidance

- [Data-source manager and request routing](../core/data-sources.md)
- [Collections and repositories](../core/database.md)
- [Test/review/fix](../validation/test-review-fix.md)
