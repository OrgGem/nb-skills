# Workflow extension registries and dual-canvas migration

[Knowledge index](../index.md) | [Category index](index.md)

Search terms: workflow, instruction, node, trigger, FieldsetLoader, fieldset, PresetFieldsetLoader, TriggerFieldsetLoader, FlowContext, NodeContext, VariableHybridInput, registerTaskType, executor, approval

Coverage: source-oriented overview, function locations and migration contracts from `CONTEXT.md` + `ADR-0002`/`ADR-0003`, refreshed 2026-11-17 against NocoBase 2.2.40 / OrgGem HEAD `d1de0537e756`.

## Overview

Workflow separates server execution from per-runtime client configuration (`src/client` legacy canvas at `/admin/settings/workflow/workflows/:id` vs `src/client-v2` modern canvas at `/admin/workflow/workflows/:id`). Both canvases operate over the same `workflows` + `flow_nodes` tables (**parallel-worlds coexistence**), with completely separate runtime registries: registering an instruction or trigger in v1 does **not** populate v2, and v2 must **never** import Formily or `@nocobase/client`.

## Main functions

| Function | Purpose / input-output notes | Detailed source |
| --- | --- | --- |
| `WorkflowServer.registerInstruction` | Instruction type and server executor class/handler -> server node execution registry. | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts:320` |
| `WorkflowServer.registerTrigger` | Trigger type and server trigger class -> server event/schedule trigger registry. | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts:310` |
| `WorkflowClientV2.registerInstruction` | Type and `Instruction` subclass/instance -> modern-client instruction registry. | `packages/plugins/@nocobase/plugin-workflow/src/client-v2/plugin.tsx:152` |
| `WorkflowClientV2.registerTrigger` | Type and `Trigger` subclass/instance -> modern-client trigger registry. | `packages/plugins/@nocobase/plugin-workflow/src/client-v2/plugin.tsx:168` |
| `WorkflowClientV2.registerTaskType` | Manual/approval task key and `TaskTypeOptions` (`title`, `collection`, `action`, `useActionParams`, `Item`, `Detail`) -> modern-client task-center integration. | `packages/plugins/@nocobase/plugin-workflow/src/client-v2/plugin.tsx:138`, type in `src/client-v2/taskCenter.ts` (used in `plugin-workflow-git-review`) |
| `WorkflowServer.trigger` | Workflow model, context and `EventOptions` (`eventKey`, `stack`, `transaction`, `deferred`) -> starts an execution through the dispatcher. | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts` (`trigger`), `src/server/Dispatcher.ts` (`EventOptions`) |
| `WorkflowServer.resume` | Pending job with updated `status`/`result` -> persists it and enqueues resumption (cluster-safe). | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts` (`resume`) |
| `WorkflowServer.updateTaskStatsByWorkflow` | `{ userId, workflowKey, type, stats }` -> refreshes task-center counters for a custom todo type. | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts` |
| `WorkflowServer.registerTaskStatsProvider` | Todo type key and `{ collectTaskStats }` -> lets the task center rebuild that type's counters (used by `plugin-workflow-git-review`). | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts:658` |
| `WorkflowServer.execute` / `start` / `recover` | Re-run a workflow through its trigger (`{ force, eventKey }`), enqueue a `QUEUEING` execution, re-dispatch lost work; used by reconcilers. | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts:611`, `:587`, `:540` |
| `Instruction` / `Trigger` (server) | Base classes: `run`/`resume` returning `IJob \| null \| void`; `on`/`off`/`validateEvent`/`execute`. | `src/server/instructions/index.ts`, `src/server/triggers/index.ts` |

For multi-step, async or human-in-the-loop features, the required modelling and examples are in [pipelines, queues and todos](../development/pipelines-and-queues.md). Checked 2026-11-29 at HEAD `80fa4ca378`, `@nocobase/plugin-workflow` 2.2.52.

## Progressive migration contract (`CONTEXT.md`)

### 1. Node `Instruction` (`fieldset` vs `FieldsetLoader`)
- **Contract home:** `Instruction` lives in `@nocobase/plugin-workflow/client-v2`; legacy v1 code may import/extend it via the allowed `v1 -> v2` direction, while legacy Formily rendering stays strictly in `src/client/`.
- **Legacy config UI (`fieldset`, lowercase):** Formily `Record<string, ISchema>` interpreted only by the legacy v1 canvas (`SchemaComponent`). Ignored by the modern canvas.
- **Modern config UI (`FieldsetLoader`):** Lazy loader `() => Promise<{ default: ComponentType }>` returning a plain **React + Ant Design v5** form (no Formily) that reads/writes `config.*`. Presence of `FieldsetLoader` is the per-node migration switch; without it, the modern canvas renders an "unmigrated node" placeholder drawer.
- **Output variables (`useVariables`):** Hook returning `VariableOption` describing downstream outputs; modern canvas adapts it to `MetaTreeNode` at the aggregation boundary.
- **Variable input (`VariableHybridInput`):** Shared modern variable-picker fed a workflow `MetaTreeNode` tree (consumes `NodeContext` + `FlowContext` directly — do not use global `VariableInput`).
- **Canvas contexts:** `FlowContext` at canvas root carries `{ workflow, nodes, refresh }`; `NodeContext` around each node carries the linked `node` object (`useNodeContext()`).
- **Block creation inside drawers:** Keep `getCreateModelMenuItem` (emits FlowModel `SubModelItem` for v2) alongside legacy `useInitializers` (v1) during dual support.

### 2. Workflow `Trigger` loaders
- Legacy Formily maps: `fieldset`, `presetFieldset`, `triggerFieldset`.
- Modern React + AntD lazy loaders: `FieldsetLoader` (trigger config), `PresetFieldsetLoader` (create-time preset; replaces retired `createConfigFormLoader`), `TriggerFieldsetLoader` (manual execution input).

### 3. Dual-runtime collection metadata registration
When a workflow plugin defines helper collections needed by client pickers/forms before schema reload:
- **Modern `client-v2`:** `this.app.addProvider(ExtendCollectionsProvider, { collections: [myCollection] })`.
- **Legacy `client`:** register on `this.app.dataSourceManager.getDataSource('main')` via `collectionManager.addCollections([myCollection])` and `dataSource.addReloadCallback(...)` (see [plugin-workflow-git-review](../custom-plugins/plugin-workflow-git-review.md)).

## Local source

- `CONTEXT.md` (sections: *Workflow Node Extension*, *Workflow Trigger Extension*, *Workflow Canvas*)
- `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts`
- `packages/plugins/@nocobase/plugin-workflow/src/client-v2/plugin.tsx`
- Custom dual-runtime example: `packages/plugins/plugin-workflow-git-review/`

## Related topics

- [Pipelines, queues and todos as workflows](../development/pipelines-and-queues.md)
- [Lifecycle and dependency order](../core/architecture.md)
- [Separate client entries](../client/runtimes.md)
- [Base registry extension](../development/extension-override.md)
- [plugin-workflow-git-review card](../custom-plugins/plugin-workflow-git-review.md)
