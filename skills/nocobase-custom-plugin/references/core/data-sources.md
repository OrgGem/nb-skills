# Data-source manager and request routing

[Knowledge index](../index.md) | [Category index](index.md)

Search terms: data source, datasource, main, external database, x-data-source, connector, collection manager

Coverage: source-oriented overview and function locations, checked 2026-11-10 against NocoBase 2.2.40 / OrgGem commit `ef97a486a689`. Full runtime behavior is not certified; verify the active version and public exports before implementation.

## Overview

The manager holds named data-source instances and a factory for source types. Each source supplies its own collection/resource capabilities. The surveyed middleware selects x-data-source, defaulting to main; custom APIs must not silently substitute the main database for another selected source.

## Main functions

Names below are lookup labels, not complete TypeScript signatures. Follow the source link for parameters, overloads, return types, implementation and nearby comments.

| Function | Purpose / input-output notes | Detailed source |
| --- | --- | --- |
| `DataSourceManager.get` | Source key -> registered source or undefined; check existence before using its services. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/data-source-manager/src/data-source-manager.ts#L48) |
| `DataSourceManager.registerDataSourceType` | Type name and constructor -> factory registration; does not create/load a named source. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/data-source-manager/src/data-source-manager.ts#L111) |
| `DataSourceManager.buildDataSourceByType` | Type and options -> constructed source; inspect initialization requirements. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/data-source-manager/src/data-source-manager.ts#L119) |
| `DataSourceManager.add` | Source instance and options -> async load/registration; replacement may close or reuse an old source. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/data-source-manager/src/data-source-manager.ts#L52) |
| `DataSourceManager.use` | Middleware and ordering options -> shared source middleware registration. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/data-source-manager/src/data-source-manager.ts#L88) |
| `DataSourceManager.middleware` | Returns routing middleware that selects the source and populates request context. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/data-source-manager/src/data-source-manager.ts#L92) |

## Extension and review notes

Extending source types, configuring a source instance and registering a collection are different operations. Verify driver capabilities, action permissions and connection cleanup; avoid assuming every source exposes Sequelize-specific behavior.

## Local source

Paths are relative to the active NocoBase source root. Use local source first; the GitHub links preserve the surveyed revision.

- `packages/core/data-source-manager/src/data-source-manager.ts`

## Related topics

- [Database and repositories](database.md)
- [Permissions](security.md)
- [Base source plugins](../base-plugins/index.md)
