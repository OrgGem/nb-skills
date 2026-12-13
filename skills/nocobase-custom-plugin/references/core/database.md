# Collections, repositories and data evolution

[Knowledge index](../index.md) | [Category index](index.md)

Search terms: collection, repository, ORM, query, filter, association, transaction, migration, schema

Coverage: source-oriented overview and function locations, checked 2026-11-10 against NocoBase 2.2.40 / OrgGem commit `ef97a486a689`. Full runtime behavior is not certified; verify the active version and public exports before implementation.

## Overview

A collection describes fields and its model/repository. Repository methods provide persistence operations. A database call does not automatically reproduce the permission enforcement of the original HTTP action. Keep schema registration separate from synchronization and existing-data migrations.

## Main functions

Names below are lookup labels, not complete TypeScript signatures. Follow the source link for parameters, overloads, return types, implementation and nearby comments.

| Function | Purpose / input-output notes | Detailed source |
| --- | --- | --- |
| `Database.getCollection` | Collection name -> registered Collection; inspect its fields/model before extending it. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/database.ts#L630) |
| `Database.getRepository` | Collection or relation path -> typed repository; inspect overloads for relation-scoped access. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/database.ts#L674) |
| `Database.registerRepositories` | Named repository constructors -> registry; verify collection binding and instantiation order. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/database.ts#L737) |
| `Repository.find` | FindOptions -> matching records; inspect filters, fields, association loading and transaction options. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/repository.ts#L542) |
| `Repository.findOne` | FindOneOptions -> one record or no record; handle absence according to the caller contract. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/repository.ts#L626) |
| `Repository.create` | CreateOptions -> created result; preserve hooks, transaction and association behavior. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/repository.ts#L680) |
| `Repository.update` | UpdateOptions -> update result; inspect actual return shape and target/filter handling before substituting for a base action. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/repository.ts#L755) |
| `Repository.destroy` | Target key(s) or DestroyOptions -> deletion operation; inspect hooks and scope before use. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/database/src/repository.ts#L859) |

## Extension and review notes

Before changing data behavior, inspect field types, association/repository overloads, transaction propagation and model events. For migrations use the host Migration API and phase conventions; this page is not a complete transaction or migration API reference.

## Local source

Paths are relative to the active NocoBase source root. Use local source first; the GitHub links preserve the surveyed revision.

- `packages/core/database/src/database.ts`
- `packages/core/database/src/repository.ts`

## Related topics

- [Lifecycle and migrations](architecture.md)
- [Permission constraints](security.md)
- [Plugin collections and layout](../development/scaffold-package.md)
