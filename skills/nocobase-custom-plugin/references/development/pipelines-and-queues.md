# Pipelines, queues and human steps as NocoBase workflows

[Knowledge index](../index.md) | [Category index](index.md) | [Workflow registries](../base-plugins/workflow.md)

Search terms: pipeline, queue, job, background job, worker, retry, polling, setInterval, state machine, status column, approval, todo, task center, manual node, registerTaskType, resume, JOB_STATUS, eventQueue, luồng xử lý, hàng đợi, tác vụ nền, phê duyệt, việc cần làm.

Coverage: checked 2026-11-29 against OrgGem HEAD `80fa4ca378`; `@nocobase/server`, `@nocobase/plugin-workflow` and `@nocobase/plugin-workflow-manual` 2.2.52. Source inspection only; recheck signatures on use.

## Requirement

When a custom-plugin feature is a **business pipeline** (ordered steps, branching, waiting on an external system or callback, retries, or a person's decision), build it from workflow parts. Do not add a private state machine, a pipeline status table and a polling loop.

| Pipeline part | Workflow part |
| --- | --- |
| What starts it (record saved, schedule, button, webhook, external event) | Preferred in this fork: plugin code inserts a row into its own requests/runs table, and a code-provisioned collection workflow fires on it. Otherwise a built-in trigger (schedule, action / custom action), or a custom `Trigger` when no row fits. |
| Each step that does work | A custom `Instruction` (node). A short step returns a resolved job; a long-running step saves a pending job and resumes it later. |
| Branching, loops, parallel paths, delays, stop | Built-in nodes (condition, multi-conditions, loop, parallel, delay, end). Do not reimplement them. |
| A person approves, fills in or decides | A workflow todo. Use the Manual node (`@nocobase/plugin-workflow-manual`) first. Register a custom task type only when the decision UI or data cannot be a manual form. |
| Step history, status, retry, cancel | The `executions` / `jobs` tables and the workflow UI. Do not add custom status columns for pipeline progress. |

When the plugin needs a workflow to work out of the box, provision a default one idempotently by a stable `key` (create-or-ensure), keep it editable by admins, and store `executionId` / `jobId` on the domain record for traceability.

Every workflow-backed pipeline in this fork has the same shape ([reference implementations](#reference-implementations)):

1. Domain code inserts a row into a plugin-owned requests/runs table (an outbox), inside the caller's transaction.
2. A managed collection workflow (`type: 'collection'`, `mode: 1` after create, `sync: false`), provisioned under a lock and found by `key`, fires on that row.
3. Custom async instructions do the steps and resume their jobs.
4. A lock-guarded reconciler timer repairs lost dispatches and jobs whose background work died with the process.

### When a private queue is still correct

Keep work outside workflow when it is infrastructure rather than a user-visible process: cleanup, cache warm-up, heartbeats, cluster housekeeping, index maintenance, sub-second or high-volume streams, or the internals of one request. For a one-user background job with progress and download (export/import style), prefer `@nocobase/plugin-async-task-manager`. Even then:

- Publish and consume through `app.eventQueue` (Redis adapter in a cluster, provided by `plugin-cluster-manager`) instead of an in-process array or a bare `setInterval`.
- Claim work atomically (`UPDATE … SET status = 'running' WHERE id = ? AND status = 'pending'`) and keep a low-frequency recovery sweep for orphaned rows.
- Subscribe in `load()`, start consumers on `afterStart`, stop them on `beforeStop`.
- A custom instruction may hand its heavy part to such a queue and resume its job when done, so the user still sees one workflow node.

Record the reason (plugin README or a `shortcut:` comment) when choosing a private queue for something that looks like a pipeline. Good private-queue reference: `plugin-microsoft-graph-gateway` (rate-limited delivery of many small items; worker under lock `ms-graph:queue-worker`, idempotency key, stale-row recovery, exponential backoff).

## Server contracts (`@nocobase/plugin-workflow`)

| API | Use | Source |
| --- | --- | --- |
| `Instruction.run(node, prevJob, processor)` | Do the step. Return `{ status: JOB_STATUS.RESOLVED, result }`, or a pending job (see the async pattern). Returning `null` exits and waits; returning `void` ends without action. | `src/server/instructions/index.ts` (`InstructionResult`) |
| `Instruction.resume(node, job, processor)` | Called when a pending job is resumed. Return the job to continue the branch. | same |
| `processor.saveJob(payload)` / `processor.exit()` | Queue a job row for saving / persist pending jobs and release the execution. | `src/server/Processor.ts` |
| `processor.isInstructionSync(node)` | `true` inside synchronous workflows: run inline, never leave a pending job. | `src/server/Processor.ts` |
| `processor.createBackgroundAbortHandle()` | Abort signal for background work when the execution is canceled or times out. | `src/server/Processor.ts` |
| `workflowPlugin.resume(job)` | After changing a pending job's `status`/`result`: persist it and enqueue resumption through the dispatcher queue (cluster-safe). | `src/server/Plugin.ts` (`resume`) |
| `workflowPlugin.abortExecutionIfExpired(execution)` | Check the execution timeout before resuming late work. | `src/server/Plugin.ts` |
| `Trigger.on(workflow)` / `off(workflow)` / `validateEvent` / `execute?` | Attach and detach event sources for enabled workflow versions; `execute` supports manual runs. | `src/server/triggers/index.ts` |
| `workflowPlugin.trigger(workflow, context, options)` | Start an execution. `options.eventKey` deduplicates (unique column on `executions`), `stack` limits recursion, `transaction` binds it to the caller, `manually: true` runs a disabled or test workflow. | `src/server/Plugin.ts` (`trigger`), `EventOptions` in `src/server/Dispatcher.ts` |
| `workflowPlugin.execute(workflow, values, { force, eventKey })` | Re-run through the trigger's own `execute` (collection trigger supports it); reconcilers use it for a requests row that never got an execution. | `src/server/Plugin.ts` (`execute`) |
| `workflowPlugin.start(execution)` / `recover()` | Enqueue an execution stuck in `QUEUEING`; re-dispatch everything the dispatcher lost. | `src/server/Plugin.ts` (`start`, `recover`) |
| `workflowPlugin.serving()` | `false` on nodes whose worker mode excludes workflow processing; gate reconcilers with it. | `src/server/Plugin.ts` (`serving`) |
| `JOB_STATUS` / `EXECUTION_STATUS` | `PENDING 0`, `RESOLVED 1`, `FAILED -1`, `ERROR -2`, `ABORTED -3`, `CANCELED -4`, `REJECTED -5`, `RETRY_NEEDED -6` (executions add `QUEUEING null`, `STARTED 0`). | `src/server/constants.ts` |
| `registerInstruction(type, ClassOrInstance)` / `registerTrigger(type, Class)` | Server registries; call from your plugin's `load()`. Pass an instance when the instruction needs your plugin (`new MyInstruction(workflowPlugin, this)`). | `src/server/Plugin.ts` |
| `registerTaskStatsProvider(type, { collectTaskStats })` | Lets the task center rebuild counters for a custom todo type (`collectTaskStats(options) => TaskStatsRow[]`). | `src/server/Plugin.ts` (`TaskStatsProvider`, `TaskStatsRow`) |
| `updateTaskStatsByWorkflow({ userId, workflowKey, type, stats })` | Update one user's counters when a custom todo row changes (`updateTasksStats` is deprecated). | `src/server/Plugin.ts` |
| `getExecutionLockKey(executionId)` + `app.lockManager.tryAcquire(key, ttl)` / `runExclusive` | Serialize work on one execution (resume, reconcile) across nodes. | `src/server/utils.ts`; `packages/core/lock-manager/src/lock-manager.ts` |
| `app.eventQueue.subscribe(channel, { idle, process, concurrency })` / `publish` | Cluster-aware queue; memory adapter by default. `publish` throws if the channel is not subscribed in this process. | `packages/core/server/src/event-queue.ts` |

All server symbols above are exported from `@nocobase/plugin-workflow` (`src/server/index.ts`).

### Example: long-running step

This follows upstream `RequestInstruction` (`plugin-workflow-request/src/server/RequestInstruction.ts`).

```ts
import PluginWorkflowServer, {
  EXECUTION_STATUS,
  Instruction,
  JOB_STATUS,
  type FlowNodeModel,
  type JobModel,
  type Processor,
} from '@nocobase/plugin-workflow';

export class ExportReportInstruction extends Instruction {
  async run(node: FlowNodeModel, prevJob: JobModel | null, processor: Processor) {
    if (processor.isInstructionSync(node)) {
      return { status: JOB_STATUS.RESOLVED, result: await exportReport(node.config) };
    }
    const { id: jobId } = processor.saveJob({
      status: JOB_STATUS.PENDING,
      nodeId: node.id,
      nodeKey: node.key,
      upstreamId: prevJob?.id ?? null,
    });
    await processor.exit(); // pending job is now persisted; the execution waits
    const abort = processor.createBackgroundAbortHandle();
    settle(this.workflow, jobId, () => exportReport(node.config, abort.signal))
      .catch((error) => processor.logger.error(`export failed: ${String(error)}`))
      .finally(() => abort.dispose());
  }

  async resume(node: FlowNodeModel, job: JobModel) {
    return job; // RESOLVED continues the branch, FAILED stops it
  }
}

async function settle(workflow: PluginWorkflowServer, jobId: string, work: () => Promise<unknown>) {
  let done: { status: number; result: unknown };
  try {
    done = { status: JOB_STATUS.RESOLVED, result: await work() };
  } catch (error) {
    done = { status: JOB_STATUS.FAILED, result: { error: String(error) } };
  }
  const job = (await workflow.app.db.getRepository('jobs').findOne({ filterByTk: jobId })) as JobModel | null;
  if (!job) return;
  const execution = await job.getExecution();
  if (await workflow.abortExecutionIfExpired(execution)) return;
  // Idempotent: a cancel, timeout or duplicate callback may have settled it already.
  if (execution.status !== EXECUTION_STATUS.STARTED || job.status !== JOB_STATUS.PENDING) return;
  job.set(done);
  await workflow.resume(job);
}
```

This promise dies with the process: after a crash the job stays `PENDING` forever. That is acceptable only for short calls (upstream `RequestInstruction` and `plugin-workflow-portainer` accept it). For anything longer, keep the step state on the requests row and add a reconciler:

- Start a timer in `afterStart` (and immediately in `load()` if `await this.app.isStarted?.()` is already true for hot-reload), clear it on `beforeStop` and `beforeReload` (plus `beforeDestroy`/`beforeDisable`), and skip ticks when `!workflowPlugin.serving()`. If using `prependListener('beforeStop', handler)` to drain before `db.close()`, mark `handler._reinitializable = true` ([lifecycle traps](../core/architecture.md#restartreload-cleanup--createappproxy-traps-nocobase-2x)).
- **Startup catch-up after restart:** Do not wait a full 2–5 minute polling interval after server startup/restart before reconciling or checking external sources (Git branches/MRs, CI gates). Schedule a short startup catch-up delay (e.g., 3–15 s via a one-shot timer or recursive `setTimeout` chain), retain catch-up pending if the distributed lock is busy or the check fails before advancing persisted `lastCheckedAt`, and clear the timer on stop/reload (`plugin-workflow-portainer` `GitPipelineService`, `plugin-workflow-ci` `CiGateWorkflowService`, `plugin-git-manager` `poller.ts`).
- **Bound outbound HTTP calls & non-blocking locks:** Pass an explicit timeout signal (`AbortSignal.timeout(20_000)` with fallback `AbortController`) to every `fetch()` inside a lock-guarded poller or reconciler so a stalled TCP connection cannot hold an in-process guard or DB advisory-lock transaction indefinitely. Wrap periodic ticks in `app.lockManager.tryAcquire('<plugin>:reconcile', 0)` + `lock.runExclusive(fn, ttlMs)` — always pass the numeric `ttlMs` second argument (`plugin-cluster-manager`'s `RedisLockAdapter` passes `ttl` directly into Redis Lua `PEXPIRE` and throws `ERR value is not an integer or out of range` if omitted), skip `LockAcquireError` quietly, and warn on non-contention errors.
- **Per-app poller state:** Never key poller/worker state in a `WeakMap<Application, State>` shared between plugin lifecycle (`this.app` Proxy) and action handlers (`ctx.app` raw instance); store it under `Symbol.for('<plugin>.<state>')` on `app`.
- Each tick handles three cases. A requests row older than a minute with no execution: `execute(workflow, { data: row.id }, { force: true, eventKey: '<plugin>:<row id>' })`. An execution still `QUEUEING`: `start(execution)`. A `PENDING` job whose domain row already finished: set the job and `resume(job)`.
- Settle with a conditional update (`jobs.update({ filter: { id, status: JOB_STATUS.PENDING }, values })`) so the reconciler and the late callback cannot both win.

A webhook callback resumes the same way: find the job by id, check it is still pending, set it and call `resume`.

### Example: managed workflow on a requests table

Condensed from `plugin-workflow-file-ocr` (`provision` and `request`):

```ts
// afterStart: create-or-ensure the managed workflow once per cluster
const lock = await this.app.lockManager.tryAcquire('reports:provision', 30_000);
await lock.runExclusive(async () => {
  const repo = this.db.getRepository('workflows');
  if (await repo.findOne({ filter: { key: 'reports-export' } })) return; // admins may edit it afterwards
  await this.db.sequelize.transaction(async (transaction) => {
    const flow = (await repo.create({
      values: {
        key: 'reports-export',
        title: 'Export report',
        type: 'collection',
        sync: false,
        enabled: false,
        config: { collection: 'reportRequests', mode: 1, condition: { workflowKey: { $eq: 'reports-export' } } },
      },
      transaction,
    })) as WorkflowModel;
    await flow.createNode({ type: 'export-report', title: 'Export report', config: {} }, { transaction });
    await flow.update({ enabled: true }, { transaction });
  });
}, 60_000);

// Domain code (an action, another plugin): enqueue = insert a row; the collection trigger starts the execution
await this.db.getRepository('reportRequests').create({
  values: { reportId, workflowKey: 'reports-export', state: 'queued' },
  transaction,
});
```

Expose the enqueue call as a plugin method (for example `request(id)`) so other plugins call it through `app.pm.get(...)` instead of writing the table themselves.

### Example: custom trigger

No custom plugin in this fork registers a trigger yet; prefer the requests-table pattern above. Write a `Trigger` only for an event source with no table row (an in-process event, a message from another system):

```ts
import { Trigger, type WorkflowModel } from '@nocobase/plugin-workflow';

export class InvoiceReceivedTrigger extends Trigger {
  private listeners = new Map<string | number, (payload: InvoicePayload) => void>();

  on(workflow: WorkflowModel) {
    const listener = (payload: InvoicePayload) => {
      this.workflow.trigger(workflow, { data: payload }, { eventKey: `invoice:${payload.id}:${workflow.id}` });
    };
    this.listeners.set(workflow.id, listener);
    this.workflow.app.on('invoice:received', listener);
  }

  off(workflow: WorkflowModel) {
    const listener = this.listeners.get(workflow.id);
    if (listener) this.workflow.app.off('invoice:received', listener);
    this.listeners.delete(workflow.id);
  }
}

// Plugin.load()
const workflowPlugin = this.app.pm.get(PluginWorkflowServer) as PluginWorkflowServer;
workflowPlugin.registerTrigger('invoice-received', InvoiceReceivedTrigger);
workflowPlugin.registerInstruction('export-report', ExportReportInstruction);
```

To start one specific workflow from plugin code without a requests row, load its current version (`workflows` repository, `filter: { key, current: true, enabled: true }`) and call `workflowPlugin.trigger(workflow, context, { eventKey, transaction })`.

## Client registration (`client-v2`)

Register the same `type` keys in `src/client-v2` (and in `src/client` only while the legacy canvas must still configure them). Upstream model: `plugin-workflow-request/src/client-v2/RequestInstruction.tsx`. Node and trigger config forms are lazy React + Ant Design components; see [workflow registries](../base-plugins/workflow.md) for `FieldsetLoader`, `PresetFieldsetLoader`, `TriggerFieldsetLoader` and `useVariables`.

```tsx
import { Plugin } from '@nocobase/client-v2';
import { tExpr } from '@nocobase/flow-engine';
import PluginWorkflowClientV2, { Instruction } from '@nocobase/plugin-workflow/client-v2';

const NAMESPACE = 'plugin-reports'; // full package name

class ExportReportNode extends Instruction {
  type = 'export-report';
  title = tExpr('Export report', { ns: [NAMESPACE, 'client'], nsMode: 'fallback' });
  group = 'extended';
  FieldsetLoader = () => import('./ExportReportFieldset'); // default export: React + antd form over config.*
}

export class PluginReportsClientV2 extends Plugin {
  async load() {
    const workflow = this.app.pm.get(PluginWorkflowClientV2) as PluginWorkflowClientV2;
    workflow.registerInstruction('export-report', ExportReportNode);
  }
}
```

## Workflow todos

1. **Manual node first.** `ManualInstruction.run` saves a pending job, creates one `workflowManualTasks` row per assignee, and the task center shows it; the user's submit resolves or rejects the job. Configuring a Manual node in the default workflow needs no plugin code (`plugin-workflow-manual/src/server/ManualInstruction.ts`).
2. **Manual node with a custom task-center view** when the decision is a plain approve/reject but the list or detail needs domain data. This is what `plugin-workflow-git-review` does. The provisioned workflow keeps a `manual` node, and its form actions map to approve (`status 1`) and reject (`status -5`). The plugin adds:
   - a resource that lists the current user's pending manual tasks joined with domain data;
   - client `registerTaskType('<plugin>-approval', TaskTypeOptions)` over that resource (`collection`, `action`, `useActionParams`, `Actions`, `Item`, `Detail`, `DetailModal`, `getPopupRecord`, `alwaysShow`);
   - server `registerTaskStatsProvider('<plugin>-approval', { collectTaskStats })` so counters can be rebuilt.

   Submitting still goes through `workflowManualTasks:submit`. Let the `manual` node create its own jobs and task rows; do not insert them yourself.
3. **Fully custom task type** only when the decision needs its own data model or several actions. You need all of:
   - a server instruction that saves a pending job and creates task rows in your own collection (`userId`, `jobId`, `executionId`, `workflowId`, `status`, `title`);
   - an action that lets the assignee settle the task: check ownership, update the job only `WHERE status = PENDING`, then call `workflowPlugin.resume(job)`;
   - counters: `registerTaskStatsProvider` plus `updateTaskStatsByWorkflow` whenever task rows change;
   - client `registerTaskType(key, TaskTypeOptions)` (`plugin-workflow/src/client-v2/taskCenter.ts`);
   - ACL: allow the list/settle actions for logged-in users but filter to `userId = currentUser`.

Do not model a human wait as a custom `PENDING` job with its own status column and resume endpoint (`du-managed-op-hitl`, agent-orchestrator `waiting_approval`). Users then never see it in the task center.

## Review checklist

- Idempotent resume: settle only when the job is still `PENDING` and the execution `STARTED`; duplicate callbacks are no-ops.
- Restart safety: no step state lives only in memory; pending work can be found again from the job or request row, and a reconciler/poller runs a short startup catch-up after restart and bounds all outbound `fetch()` calls with timeouts.
- Lifecycle & proxy safety: timers/cron jobs are removed on both `beforeStop` and `beforeReload` (not only dead `plugin.beforeStop()`/`beforeUnload()` methods), `prependListener('beforeStop')` sets `_reinitializable = true`, and per-app state uses `Symbol.for(...)` rather than `WeakMap<Application>`.
- Cluster safety: provisioning, reconciling and resuming run under `lockManager` locks; queues go through `app.eventQueue`; consumers claim atomically.
- Provisioning: managed workflows are found by `key`, created once, and not overwritten after an admin edits them.
- Never patch `processor` methods in `resume()`; keep instructions on the public contract.
- Cancellation and timeout: honour the abort signal; check `abortExecutionIfExpired` before resuming.
- Sync workflows: `isInstructionSync(node)` paths never leave a pending job.
- Tests: `getApp({ plugins: [...] })` from `@nocobase/plugin-workflow-test`, then trigger and assert on `executions` / `jobs`; its `asyncResume` instruction shows a minimal pending-then-resume case.

## Reference implementations

Surveyed 2026-11-29 at HEAD `80fa4ca378`. Paths are under `packages/plugins/`. Line numbers are current working-tree positions and will drift, so search for the symbol. `plugin-workflow-file-ocr` and `plugin-workflow-knowledge-base` are untracked (working tree only) at that HEAD.

| Need | Copy from | Where |
| --- | --- | --- |
| Async instruction + reconciler, one compact file | `plugin-workflow-file-ocr` | `src/server/plugin.ts`: `FileOcrInstruction` `:40`, `registerInstruction` `:112`, `provision` (lock `file-ocr:provision`) `:168`, `request()` outbox insert `:193`, `reconcile` `:339` (`resume` `:371`, `execute(…, { force, eventKey })` `:377`) |
| Multi-stage async pipeline + reconciler | `plugin-workflow-knowledge-base` | `src/server/plugin.ts`: `VectorizeInstruction` `:30`, six `kb-vectorize-*` stages `:92`, reconcile lock `kb-vectorization:reconcile` `:251`, recover a lost dispatch with `trigger(…, { eventKey })` `:361`, `start` a `QUEUEING` execution `:369`; `src/server/provision.ts` |
| Outbox enqueue under a row lock, condition on `workflowKey` | `plugin-data-cloner` | `src/server/services/DataClonerWorkflowService.ts`: `provisionWorkflow` (lock `data-cloner:provision`) `:191`, `enqueueRun` `:255`, `reconcile` `:539` (`recover()` `:542`, `execute(force)` `:574`) |
| Sync/async bridge for short calls (no reconciler) | `plugin-workflow-portainer` | `src/server/instructions/helpers.ts` `runPortainerWorkflowTask` `:157` (resume `:224`) |
| Execution lock around a late resume | `plugin-workflow-git-review` | `src/server/llm-instruction.ts` `tryAcquire(getExecutionLockKey(…))` `:290` |
| Manual node + custom task-center view | `plugin-workflow-git-review` | server: `templates.ts` `manual` node `gr_approval` `:93`, `plugin.ts` `registerTaskStatsProvider` `:277`, `approvals.ts` `collectApprovalTaskStats` `:225`; client-v2: `index.tsx` `registerTaskType` `:26`, `Approvals.tsx` `reviewApprovalTaskType` `:221` |
| Another plugin starting the pipeline | `plugin-file-preview-auth` → `plugin-workflow-file-ocr` | `plugin-file-preview-auth/src/server/plugin.ts:439` (`pm.get('plugin-workflow-file-ocr').request(id)`) |
| Manual test run of a managed workflow | `plugin-workflow-git-review` | `src/server/manual-test.ts:74` (`trigger(…, { manually: true })`) |
| Client node registration (v1 + v2) | `plugin-workflow-portainer`, `plugin-workflow-build-guide` | `src/client-v2/instructions.tsx`, `src/client/instructions.tsx` |
| Upstream canonical shapes | `@nocobase/plugin-workflow-request`, `@nocobase/plugin-workflow-manual` | `src/server/RequestInstruction.ts`; `src/server/ManualInstruction.ts`, `src/client-v2/plugin.tsx` (`registerTaskType`) |

Tests to copy: `plugin-workflow-file-ocr/src/server/__tests__/workflow.test.ts`, `plugin-workflow-knowledge-base/src/server/__tests__/native-workflow.integration.test.ts`, `plugin-workflow-git-review/src/server/__tests__/approval-flow.integration.test.ts`, `plugin-data-cloner/src/server/__tests__/data-cloner.integration.test.ts`, `plugin-workflow-portainer/src/server/__tests__/portainer-workflow.test.ts`.

Do not copy:

- `plugin-document-understanding/src/server/workflow/DocumentUnderstandingInstruction.ts`: polls status with in-process `setTimeout` (`:147`, `:239`); after a crash the job stays `PENDING`.

### Hand-rolled pipelines still to migrate

| Plugin | Today | Target |
| --- | --- | --- |
| `plugin-build-visualization-block` | Build queue in `src/server/actions/build.ts`: event queue or poll, claim, heartbeat, timeout sweep (`plugin-build-ui-template` 1.1.0 already migrated via `BuildUiTemplateWorkflowService` + `aiBuildUiTemplateRuns`). | Runs table + collection trigger + async instructions, as `plugin-workflow-build-guide` / `plugin-build-ui-template` do. |
| `plugin-git-manager` review queue | `src/server/actions/review.ts` (event queue + per-item lock). | Cutover to `plugin-workflow-git-review` in progress (`services/review-service.ts`). |
| `plugin-file-search` | `src/server/queue.ts`: 5 s poller whose lock TTL is shorter than a long index run; no retry or stale recovery. | Async instruction + reconciler, as in `plugin-workflow-file-ocr`. |
| `plugin-agent-orchestrator` loop approvals | `waiting_approval` / `waiting_human` states in `LoopRunStateMachine` / `LoopWorkerService`. | Workflow todo (task type) for the human step; the agent loop runtime itself stays. |
| `plugin-workflow-document-understanding` `du-managed-op-hitl` | Custom `PENDING` wait resumed by `resumeOperationHitl`. | Manual node or a task type. |
| `plugin-skill-registry` source sync | Maintenance cron over a runs table. | Optional: collection trigger + async instruction. |

Stay outside workflow: `plugin-microsoft-graph-gateway` delivery queue, lock-guarded housekeeping timers (carbone, api-manager, crypto-toolkit, app-observability, knowledge-base session prune), `plugin-n8n` collector, `plugin-uipath-orchestrator` polling and alerts, per-node caches and rate limits. `plugin-user-memory`'s cron runs on every node unless `plugin-ha-scheduler` is active. The registry in `plugin-cluster-manager/src/shared/worker-processes.ts` lists the hand-rolled workers; its `file-preview-auth:ocr` entry is stale.

## Related topics

- [Workflow registries and dual-canvas migration](../base-plugins/workflow.md)
- [Lifecycle and dependency order](../core/architecture.md)
- [Extension and override](extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
