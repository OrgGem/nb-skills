# NocoBase knowledge index

[Skill entry](../SKILL.md) | [Function lookup](symbols.md) | [Source map and provenance](sources.md)

## How to retrieve information

This is an optional routing page, not a required pre-read. When the exact topic/plugin is already known, open it directly and skip this index. The table and category links are a menu: choose the relevant entry rather than opening every destination. Search a large topic for the needed heading/function and read that span first.

1. Identify the task, symptom and runtime; select a row below.
2. Read only the topic's relevant overview/function rows. Do not preload the entire topic, category or knowledge base when a smaller section answers the question.
3. Follow a definition link or inspect the listed local source when exact signatures, ordering, return values or version compatibility matter.
4. Trace the caller and a relevant test before extending/overriding behavior. Follow a related-topic link only if the behavior crosses that boundary.
5. If the topic is absent or contradicts current evidence, investigate rather than infer an undocumented API. The user authorizes agents to correct and extend this skill autonomously after verification; follow [knowledge maintenance](maintenance/index.md). Keep unresolved claims explicitly uncertain.

For independent or sizeable source lookups, consider [a lightweight lookup subagent](maintenance/delegated-lookup.md). For a small direct lookup, avoid delegation overhead. Both paths must preserve the same source/version evidence.

Stop following references once the current question has sufficient evidence. Related topics and backlinks do not create mandatory reading chains. For broad tasks, expand deliberately one unresolved domain at a time. In the user response, describe only the structure relevant to their request, not the whole directory tree.

## Route by task or symptom

| Task / search terms | Start here | Follow when needed |
| --- | --- | --- |
| Architecture, kiến trúc, plugin lifecycle, load/install/upgrade, beforeStop, beforeReload, prependListener, cronJobManager, timer leak, WeakMap, MaxListenersExceededWarning | [Core architecture](core/architecture.md) | [Scaffold](development/scaffold-package.md) |
| API, resource, endpoint, action, 404, middleware, wrapped data | [Resources/actions](core/resources.md) | [Security](core/security.md), [Data sources](core/data-sources.md) |
| Collection, bảng, query, repository, transaction, migration | [Database](core/database.md) | [Lifecycle/migration](core/architecture.md), [Security](core/security.md) |
| Login, đăng nhập, auth, ACL, quyền, role, snippet, 401/403 | [Auth/ACL](core/security.md) | [Base plugin map](base-plugins/index.md) |
| Data source, connector, nguồn dữ liệu, external DB, x-data-source | [Data sources](core/data-sources.md) | [Repositories](core/database.md) |
| v1, Formily, SchemaComponent, initializer, schema settings | [Client v1](client/v1.md) | [Runtime/migration guide](client/runtimes.md) |
| v2, FlowEngine, FlowModel, block, field, flow, context | [Client v2](client/v2.md) | [Runtime/settings guide](client/runtimes.md) |
| Workflow, node, instruction, trigger, FieldsetLoader, quy trình | [Workflow](base-plugins/workflow.md) | [Client runtimes](client/runtimes.md) |
| Pipeline, queue, background job, worker, retry, polling, restart catch-up, fetch timeout, approval, todo, task center, hàng đợi, phê duyệt, việc cần làm | [Pipelines & queues as workflows](development/pipelines-and-queues.md) | [Workflow](base-plugins/workflow.md) |
| AI, LLM provider, tool, SKILLS.md, SKILL.md, Skill Hub, Skill Registry | [AI & skill systems](base-plugins/ai-and-skills.md) | [Custom plugin catalog](custom-plugins/index.md) |
| File, tệp, attachment, storage, upload/download, S3, preview | [File manager](base-plugins/files.md) | [Security](core/security.md) |
| Create plugin, tạo mới, package.json, peerDependencies, entries | [Scaffold/package](development/scaffold-package.md) | [Architecture](core/architecture.md) |
| Extend, override, hook, ghi đè, subclass, registry | [Extension/override](development/extension-override.md) | Corresponding core/client/base-plugin topic |
| Test, review, fix bug, hồi quy, regression, diagnosis | [Test/review/fix](validation/test-review-fix.md) | Corresponding domain topic |
| Build, pack, tgz, missing bundle, no-dts, locale, dependencies | [Build/package validation](validation/build-package.md) | [Manifest](development/scaffold-package.md) |
| OrgGem fork, Windows, PowerShell, local conventions | [Fork profile](profiles/orggem.md) | Current repository AGENTS files |
| Known function/symbol name | [Function lookup](symbols.md) | Linked topic -> exact source definition |
| Stale knowledge, different library/plugin version, sửa kiến thức | [Knowledge maintenance](maintenance/index.md) | Affected topic and source evidence |
| Optional lightweight search/read worker, subagent | [Delegated lookup](maintenance/delegated-lookup.md) | Relevant domain page |
| Custom plugin examples, plugin tham khảo, editable extensions | [Custom plugin catalog](custom-plugins/index.md) | Per-plugin source and test navigation |

## Category directories

- [core/](core/index.md): shared server foundations and request/data behavior.
- [client/](client/index.md): v1, v2 and cross-runtime maintenance.
- [base-plugins/](base-plugins/index.md): domain plugins and extension registries.
- [custom-plugins/](custom-plugins/index.md): important user-owned reference plugins; scoped updates allowed.
- [development/](development/index.md): creation, update and extension procedures.
- [validation/](validation/index.md): test/review/fix and build/package evidence.
- [profiles/](profiles/index.md): repository-specific conventions.
- [maintenance/](maintenance/index.md): evidence-based self-updates and optional delegated retrieval.

## Coverage and maintenance contract

The knowledge base targets the surveyed NocoBase 2.x architecture. Function pages contain **selected source-oriented summaries**, not an exhaustive API reference or proof of runtime behavior. The source links pin an OrgGem revision; local source may have moved or changed. Never assume a fork-only method exists upstream.

Core/base plugin implementations are protected, read-only references; custom plugin implementations may be updated within the task. Knowledge pages about either category may be corrected with evidence. See [ownership rules](../SKILL.md#ownership-and-permitted-changes).

For a new topic, use: title/navigation -> search terms -> version/coverage -> overview -> main-function table -> extension/review notes -> local source -> related topics. Each function row describes purpose and input/output shape, and links to the exact definition. Label internal or implementation-navigation APIs explicitly; verify exports before recommending them as extension points.

Keep each topic authoritative in one location. Other categories link to it rather than duplicating its explanation. Update this index and `symbols.md` when adding or moving a topic. Preserve source dates and bounded claims; do not silently upgrade an orientation page into a runtime-verified guide.

Standing user authorization permits these maintenance edits during normal skill use. It does not make a newer implementation universally correct for older releases: retain or qualify older guidance when both versions remain relevant. See [the maintenance procedure](maintenance/index.md) for evidence and validation requirements.

Areas not yet deeply catalogued include workflow executor crash recovery, cache/lock internals, detailed legacy UI-schema persistence and specialized non-SQL database drivers. Use the base-plugin/source discovery path for these topics.
