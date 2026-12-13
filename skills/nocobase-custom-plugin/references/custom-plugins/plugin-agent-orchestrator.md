# plugin-agent-orchestrator: AI agent orchestration and monitoring

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Coordinates AI employee loop/harness execution, monitoring, policy and memory integration.

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-17 at `d1de0537e756`).
- Custom package version: `1.2.6`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-agent-orchestrator/`.
- State: Working tree contains uncommitted changes; check each local file before reuse.
- v1 and v2 source entry files are present; feature parity and browser behavior are unverified.
- Evidence level: manifest/source-navigation inspection; no build or tests run for this catalog.

## Main functions and entry points

Names are navigation labels, including classes with several methods; inspect signatures, public exports and consumers before reuse.

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginAgentOrchestratorServer.load` | Registers plugin resources and services. | [local modified source](D:/Git/nocobase-beta-port/packages/plugins/plugin-agent-orchestrator/src/server/plugin.ts); `src/server/plugin.ts:215` |
| `LoopWorkerService` | Coordinates execution of loop work; inspect its state/claim contracts before reuse. | [local modified source](D:/Git/nocobase-beta-port/packages/plugins/plugin-agent-orchestrator/src/server/services/LoopWorkerService.ts); `src/server/services/LoopWorkerService.ts:142` |
| `PluginAgentOrchestratorClient.load` | Registers modern-client settings tabs. | [pinned source](https://github.com/OrgGem/nocobase-beta/blob/d1de0537e756002c8778c5970611d1c8f8c83220/packages/plugins/plugin-agent-orchestrator/src/client-v2/plugin.tsx#L7); current `src/client-v2/plugin.tsx:9` |

Declared plugin peers: `@nocobase/plugin-ai`; `plugin-git-manager` is optional (`peerDependenciesMeta`). Inspect actual installed versions and load order.

## Test starting point

[src/server/__tests__/loop-trigger-service.test.ts](D:/Git/nocobase-beta-port/packages/plugins/plugin-agent-orchestrator/src/server/__tests__/loop-trigger-service.test.ts) — located, not run during this survey. Read the setup and assertions to determine its actual coverage.

## Adaptation and review notes

Inspect worker claims, state transitions, budget enforcement and cleanup before changing execution behavior. Current uncommitted changes require particular care.

## Related guidance

- [Relevant domain guide](../core/architecture.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
- [Knowledge maintenance](../maintenance/index.md)

Reference status is not a correctness guarantee. Preserve unrelated local work. Refresh this card when source/version evidence changes, and do not infer permission to change upstream packages from custom-plugin editability.
