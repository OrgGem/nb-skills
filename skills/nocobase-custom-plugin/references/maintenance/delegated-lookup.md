# Optional lightweight source lookup

[Knowledge index](../index.md) | [Maintenance rules](index.md)

Search terms: subagent, delegation, research, search, read files, invoke_subagent, Agent tool, Explore, tra cứu.

## When it helps

The user permits optional autonomous delegation of bounded reading/search work to a read-only research subagent. Consider it for independent module questions, locating definitions/exports/consumers, finding relevant tests or comparing a small version-specific API surface when many file reads would clutter the main conversation context. Read a known small file or run `codegraph_explore` directly when delegation would cost more than the lookup.

This is optional. If subagent tools are unavailable or delegation is disallowed by current instructions, use direct lookup and state any actual limitation. Do not block a task solely because this optional optimization cannot run.

## Choose the worker

- **Antigravity:** use `invoke_subagent` with `TypeName: "research"` (read-only sandbox with codebase search and file-reading tools) and default `Model` to `"inherit"`.
- **Claude Code:** use the `Agent` tool with `subagent_type: "Explore"` (read-only search and file-reading tools, no Edit/Write), state the search breadth ("medium" or "very thorough"), and omit `model` to inherit the parent model.
- Do not modify global configuration or switch models silently. Default to one worker per independent research slice; avoid recursive spawning and large parallel repository scans.

## Give a bounded, read-only task

Pass only the specific question, necessary constraints and selected source/reference paths or excerpts. Do not copy the entire skill, catalog or parent investigation into the worker prompt. A worker also follows progressive retrieval and returns a concise answer with evidence pointers, not all source text it read.

Specify the source root, expected repository/version if known, exact question, runtime, likely paths, permitted read-only tools (`codegraph` when `.codegraph/` exists, focused grep/search, bounded file reads) and the required return format. Workers must not edit plugins, this skill or configuration; must not build/install/enable anything; and must not spawn more workers. Ask them to report missing evidence rather than guess.

Example request to a read-only lookup subagent (`research` / `Explore`):

```text
Read-only lookup in <source-root>. For <runtime and exact package/version>, determine
how <symbol/behavior> is registered and called. Start in <two likely directories>.
Find its public export, definition, one real consumer and a relevant test if present.
Use CodeGraph (if .codegraph/ exists) or focused searches and bounded file reads.
Return the evidence fields below; do not dump full source files.
```

## Required result

| Field | What to return |
| --- | --- |
| Scope | Repository/root, commit or modified-source state, relevant package versions, runtime |
| Answer | Short direct answer to the assigned question |
| Definition/export | File:line, symbol, public export location or explicit absence/uncertainty |
| Function contract | Important parameters, result/async behavior and side effects relevant to the task |
| Consumer/order | One actual call/registration site and any lifecycle constraint found |
| Test | Relevant test path; say whether merely located, read or actually run (lookup only reads) |
| Evidence gaps | What is still unknown, conflicting, not found or version-specific |
| Skill correction candidate | Exact topic/claim affected, suggested bounded correction and source evidence; no write |

Keep the return focused, usually a short explanation plus 3–6 evidence references. Negative results should include the searched scope so the parent can distinguish absence from an incomplete search.

## Parent integration

Use the result to avoid repeating the whole search. Verify the decisive definition/export/caller when a change, disputed claim or authorization-sensitive behavior depends on it. Resolve contradictory results against the active source; do not treat the worker's confidence as evidence.

The parent owns the conclusion and any [skill maintenance](index.md). Apply corrections with version qualifiers, integrate changes to indexes and report the update. Keep substantive design, code review and implementation in the main agent or user-requested roles; a lookup summary is not a substitute for those tasks.
