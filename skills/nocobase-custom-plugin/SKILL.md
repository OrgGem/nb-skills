---
name: nocobase-custom-plugin
description: "Create, update, debug, test, review, build and package custom NocoBase plugins for client v1/v2 and server. Includes on-demand core/base API navigation, editable custom-plugin references and version-aware knowledge maintenance. Based on NocoBase 2.x; investigate other architectures separately."
---

# NocoBase custom plugins

This entry is a compact router. Detailed knowledge lives under `references/`; retrieve only what the current request needs. The initial survey covers NocoBase 2.x and its legacy v1/modern v2 client runtimes, not every platform release.

## Ownership and permitted changes

- **Custom plugins:** may be updated/fixed within the assigned task; catalog examples are editable, not frozen. Preserve unrelated work and verify actual ownership.
- **NocoBase core and official/base/pro plugins:** read/search/reference only. Do not patch their source/manifests/installed copies or change their versions to work around custom defects. In the surveyed fork, protect `packages/core/**` and upstream `packages/plugins/@nocobase*/**`; ownership protection also applies elsewhere.
- **This skill:** the user authorizes evidence-based self-correction and improvement without repeated approval. Updating knowledge about core/base is allowed; changing their implementation is not. This permission does not extend to unrelated configuration or memories.

## Retrieve progressively

1. Determine the requested outcome and runtime from available context. Reuse verified facts already in the conversation; inspect repository rules, ownership and versions before operations that depend on them.
2. If the relevant topic or plugin is known, go directly to that page or section. Otherwise consult [the knowledge index](references/index.md); use [function lookup](references/symbols.md) only when searching a symbol. Neither index is mandatory on every invocation.
3. Start with the smallest useful overview or function row, usually one topic. Follow a source/ref link only to answer a concrete unresolved question. Navigation, related-topic and backlink lists are options, not reading assignments.
4. Search before reading large files: when `.codegraph/` exists at the repository root, use `codegraph_explore` (MCP) or `codegraph explore "<symbol or question>"` (CLI) first to retrieve line-numbered source and call paths in one shot; otherwise use `rg --files` for paths and focused `rg -n` with limited context for headings/symbols, then read the relevant span. Do not concatenate all Markdown files, preload entire folders or expand every link into context. Broaden only when the actual task needs cross-module coverage.
5. Stop retrieval when the question is answered or there is enough evidence for the next action. Keep concise findings and source pointers; avoid repeatedly loading unchanged material.

For a conceptual question, summarize only the relevant structure and function roles. For implementation/review, inspect the decisive definition, export and caller. Do not turn a small question into a repository audit or narrate the entire skill taxonomy to the user.

## Structure and entry points

| Area | Contents / optional entry |
| --- | --- |
| `references/core/` | [Architecture](references/core/architecture.md), resources, database, auth/ACL and data sources |
| `references/client/` | [Runtime guide](references/client/runtimes.md), v1 and v2 function maps |
| `references/base-plugins/` | [Official/base references](references/base-plugins/index.md), read-only |
| `references/custom-plugins/` | [Editable custom examples](references/custom-plugins/index.md); open only the relevant card |
| `references/development/` | [Scaffold/package](references/development/scaffold-package.md), [extend/override](references/development/extension-override.md), [pipelines/queues as workflows](references/development/pipelines-and-queues.md) |
| `references/validation/` | [Test/review/fix](references/validation/test-review-fix.md), [build/pack](references/validation/build-package.md) |
| `references/profiles/` | [OrgGem conventions](references/profiles/orggem.md), only when that project's rules matter |
| `references/maintenance/` | [Knowledge updates](references/maintenance/index.md), [optional delegated lookup](references/maintenance/delegated-lookup.md), only when used |

[Source provenance](references/sources.md) provides the initial baseline and navigation paths. Check the active package/plugin version when an API or command depends on it; do not assume a pinned example matches the current host.

## Apply the selected guidance

**Pipelines and queues are workflows.** When a feature has ordered steps, waits on an external system, retries, or needs a person's decision, model it as workflow triggers/instructions, with human steps as workflow todos (Manual node first, a custom task type only when needed), instead of a private status table and polling loop. Read [pipelines and queues](references/development/pipelines-and-queues.md) before designing or reviewing such a feature; it also lists the infrastructure cases where a private `app.eventQueue` consumer is still correct.

Keep v1/v2 imports and entries distinct; v2 must not import v1 directly or transitively. Preserve saved schemas, model keys, resource names and data unless the requested change intentionally migrates them. Use supported custom-plugin extension points and verify registration/lifecycle assumptions — in particular, wire server timer/cron cleanup to `beforeStop` and `beforeReload` events (core `PluginManager` never invokes `plugin.beforeStop()`/`beforeUnload()`), tag `prependListener('beforeStop', fn)` callbacks with `_reinitializable = true`, and key per-app runtime state with `Symbol.for(...)` rather than `WeakMap<Application>` ([lifecycle traps](references/core/architecture.md#restartreload-cleanup--createappproxy-traps-nocobase-2x)).

Run checks appropriate to the actual change and repository rules. Build-only work does not imply starting services or changing a database. For standard artifact inspection, run [inspect_plugin.py](scripts/inspect_plugin.py) with `--plugin <directory>` and optionally `--artifacts` or `--archive <file>`; read its code only when needed. Structural checks are not freshness, typecheck or runtime proof.

Optional lookup workers (`invoke_subagent` with `TypeName: "research"` in Antigravity) receive only the question, source scope, required rules and relevant excerpts/paths, not the whole knowledge base. Default `Model` to `"inherit"` unless the user explicitly asks for another model. The parent integrates concise evidence; delegation is not required for a small lookup.

Report the requested result, material evidence and remaining gaps. Mention scoped skill corrections when made; do not reproduce unrelated reference content.
