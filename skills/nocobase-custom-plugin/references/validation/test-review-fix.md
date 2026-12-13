# Test, review and bug-fix workflow

[Knowledge index](../index.md) | [Validation index](index.md)

Search terms: test, review, bug, regression, tái hiện, kiểm thử, sửa lỗi, ACL, compatibility.

## Select the requested mode

| Mode | Work | Result |
| --- | --- | --- |
| Test | Inspect existing tests; add/run checks for requested behavior | Commands, matched tests, results and coverage limits |
| Review | Read changes, upstream contracts, consumers and relevant tests | Actionable findings with severity, trigger, impact and file:line evidence; keep review read-only |
| Fix bug | Reproduce or establish the faulty path, make a scoped correction and verify it | Root cause, custom-plugin change, regression evidence and remaining uncertainty |

A review request does not imply edits. A clear fix request authorizes normal scoped implementation; do not introduce a separate approval gate for each reversible edit.

## Route the evidence to the domain

- Missing endpoint, wrong payload envelope: [resources](../core/resources.md).
- Unauthorized access, lost row/field filters: [security](../core/security.md).
- Incorrect queries, associations or upgrade behavior: [database](../core/database.md).
- Wrong database/source selected: [data sources](../core/data-sources.md).
- Missing UI, wrong registry, broken saved configuration: [v1](../client/v1.md) or [v2](../client/v2.md).
- Workflow/file behavior: [base-plugin map](../base-plugins/index.md).
- Build succeeds but delivery fails: [build/package](build-package.md).

## Test meaningful boundaries

Use the existing framework and a controlled environment. Reproduce the original bug before the fix when feasible. A useful regression distinguishes the faulty behavior from the intended contract, rather than asserting the implementation's current wording or private structure.

- HTTP/action changes: verify routing, permissions, wrapper and relevant record/field restrictions through the actual resource path.
- UI changes: exercise the affected runtime, registration/selection, rendering, settings save and reload where applicable.
- Overrides: test the intended changed case and preserved behavior, plus the registration/order assumption.
- Data changes: test update behavior with existing data, not only an empty install.
- Packaging: inspect a freshly built actual archive; existing local dist output can hide missing packaged files.

Follow repository rules for serial server tests and test databases. Use mocks for bounded unit behavior, while naming what they leave unverified. Do not reset a live database or start external services just to fill a checklist.

- **SQLite test cleanup pitfall:** NocoBase `Repository.destroy({ filter: {} })` is a no-op. In integration test `beforeEach` cleanup, pass an explicit predicate such as `{ filter: { id: { $gt: 0 } } }` so rows from prior tests do not linger and trigger `SQLITE_BUSY` or cross-test pollution.
- **Server lifecycle & HA review checks:** When reviewing or debugging server plugins, explicitly check against [architecture lifecycle traps](../core/architecture.md#restartreload-cleanup--createappproxy-traps-nocobase-2x) and [pipelines/queues](../development/pipelines-and-queues.md#review-checklist):
  1. Dead `async beforeStop()` / `async beforeUnload()` / `async beforeDestroy()` methods never wired to `this.app.on('beforeStop' | 'beforeReload' | 'beforeDestroy', ...)`.
  2. `this.app.prependListener('beforeStop', fn)` missing `(fn as { _reinitializable?: boolean })._reinitializable = true`.
  3. `app.cronJobManager.addJob(...)` without matching `removeJob(...)` on `beforeStop`/`beforeReload`, or without `if (cronJobManager.started) job.start()` on runtime rescheduling.
  4. `setInterval` / `runWithDistributedLock` started in `load()` without cleanup on `beforeStop`/`beforeReload`, risking `ConnectionManager.getConnection was called after the connection manager was closed!`.
  5. `WeakMap<Application, State>` shared between plugin code (`this.app` Proxy) and action handlers (`ctx.app` raw `Application`).
  6. Pollers without startup catch-up after restart or without `AbortSignal` timeouts on outbound `fetch()`.

## Review findings

Report a concrete problem only when supported by source or observed behavior. For each finding give severity, affected file/line, triggering conditions, consequence and the contract violated. Distinguish confirmed defects from hypotheses needing runtime verification. Avoid treating every unconventional pattern as a bug.

After a fix, run relevant tests and the required lint/typecheck/build checks for its scope. Report blockers accurately. If no actionable issue is found, state that and name significant gaps; do not claim that limited review proves complete correctness.
