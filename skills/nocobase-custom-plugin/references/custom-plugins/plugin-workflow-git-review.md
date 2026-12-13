# plugin-workflow-git-review: Native workflow AI Git review

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Implements managed NocoBase workflow instructions, approval task types, guarded repository read access and dual-client configuration for Git Manager AI code reviews.

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-17 at `d1de0537e756`).
- Custom package version: `1.0.10` at HEAD (`1.0.11` in uncommitted working tree); host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-workflow-git-review/`.
- v1 and v2 source entry files are present and isolate workflow registrations per runtime.
- Evidence level: manifest/source-navigation inspection.

## Main functions and entry points

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginWorkflowGitReviewServer.load` | Registers server workflow instructions, ownership/graph guards and review provisioning actions. | `src/server/plugin.ts:261` (HEAD; `:269` in working tree) |
| `PluginWorkflowGitReviewClientV2.load` | Registers `ExtendCollectionsProvider`, modern workflow instructions, manual fallback, `git-review-approval` task type and settings tab. | `src/client-v2/index.tsx:11` |
| `PluginWorkflowGitReviewClient.load` | Registers legacy collection metadata (with reload callback), v1 workflow instructions, the `git-review-approval` task type and legacy settings entry. | `src/client/index.tsx:18` |

Declared plugin peers: `@nocobase/plugin-workflow`, `@nocobase/plugin-workflow-manual`, `@nocobase/plugin-ai`, `plugin-git-manager`. Note: `plugin-git-manager` must be built before building `plugin-workflow-git-review`.

## Test starting point

`packages/plugins/plugin-workflow-git-review/src/server/__tests__/native-workflow.integration.test.ts` and `src/client/__tests__/workflow-runtime.test.tsx`.

## Adaptation and review notes

Canonical reference for dual-runtime workflow instruction isolation (v2 never imports v1), registering helper collection metadata in both client runtimes, and pairing custom workflow plugins with a prerequisite custom provider plugin (`plugin-git-manager`).

## Related guidance

- [Workflow extension registries](../base-plugins/workflow.md)
- [Separate client entries](../client/runtimes.md)
- [Fork CI build order](../profiles/orggem.md)
