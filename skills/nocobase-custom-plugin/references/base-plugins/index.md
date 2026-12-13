# Base plugin navigation

[Knowledge index](../index.md) | [Function lookup](../symbols.md)

Base plugins connect framework capabilities to domain behavior. Core API registration does not automatically implement a base plugin's persisted configuration, UI or lifecycle.

**Ownership: NocoBase official/base plugins — read-only references. Do not modify or upgrade their source, manifests, installed copies or versions.** For examples that may be updated within a custom-plugin task, use [the custom-plugin catalog](../custom-plugins/index.md). Knowledge pages describing base APIs may still be corrected under [maintenance authorization](../maintenance/index.md).

| Domain / plugin | First knowledge page | Local discovery root relative to NocoBase |
| --- | --- | --- |
| Workflow / `plugin-workflow` | [Workflow registry](workflow.md) | `packages/plugins/@nocobase/plugin-workflow/src/` |
| Files / `plugin-file-manager` | [Files/storage](files.md) | `packages/plugins/@nocobase/plugin-file-manager/src/` |
| AI, LLM & Skills / `plugin-ai`, `@nocobase/ai` | [AI & skill systems](ai-and-skills.md) | `packages/core/ai/src/`, `packages/plugins/@nocobase/plugin-ai/src/` |
| Authentication / `plugin-auth` | [Auth core](../core/security.md) | `packages/plugins/@nocobase/plugin-auth/src/` |
| Authorization / `plugin-acl` | [ACL core](../core/security.md) | `packages/plugins/@nocobase/plugin-acl/src/` |
| Data-source management / `plugin-data-source-manager` | [Source manager core](../core/data-sources.md) | `packages/plugins/@nocobase/plugin-data-source-manager/src/` |
| Main source / `plugin-data-source-main` | [Sources](../core/data-sources.md), [Database](../core/database.md) | `packages/plugins/@nocobase/plugin-data-source-main/src/` |
| UI-schema persistence / `plugin-ui-schema-storage` | [v1](../client/v1.md), then source investigation | `packages/plugins/@nocobase/plugin-ui-schema-storage/src/` |

Workflow, file manager and AI/skills currently have dedicated function summaries. The other rows route to shared concepts and a real source root; they are not claims of a complete base-plugin survey.

## Investigating another base plugin

1. Find its installed `package.json`, server/client entries and public exports.
2. Read the Plugin class and locate registries, exported base classes, events and lifecycle setup.
3. Trace a small existing extension and the base plugin's consumer of that registration.
4. Check the specific v1 and/or v2 entry; public exports can differ.
5. Inspect focused tests for permission, persistence and lifecycle semantics needed by the task.

Use `rg --files packages/plugins/@nocobase/<plugin>/src` and `rg -n 'register|extend|export|beforeLoad|load\(' <relevant-directory>` as navigation, not as proof that every matching symbol is a public API. If a pro plugin is absent, obtain its authorized standalone source or report the missing evidence; do not invent its internals.

Apply [the extension investigation procedure](../development/extension-override.md) before choosing a patch.
