# Architecture and lifecycle

[Knowledge index](../index.md) | [Category index](index.md)

## What a plugin is

In the NocoBase 2.x architecture, a plugin is an npm package whose server and optional client entries extend the host. The server and browser instantiate different plugin classes; they do not share an in-memory instance. Collections, action handlers, background services, and UI configuration can belong to the same package. Installing/resolving a package, enabling it, loading it, building it, and publishing it are separate operations.

```text
Host Application + PluginManager
  server plugin -> ResourceManager -> action/middleware -> service/repository
                     auth + ACL                         -> database
  v1 client     -> React/Formily + SchemaComponent + initializer/settings registries
  v2 client     -> React + FlowEngine + FlowModel/Flow/Context
  both clients  -> API client -> server resources
```

Core modules supply capabilities. Base plugins implement application features and often expose registries for other plugins. A custom plugin should use these APIs rather than duplicate entire base implementations.

| Area | Responsibility and source to inspect |
| --- | --- |
| `@nocobase/server` | Application, server Plugin, PluginManager, lifecycle, HTTP middleware |
| `@nocobase/database` | Collections, models, repositories, transactions, database events, migrations |
| `@nocobase/resourcer` and `@nocobase/actions` | Named resource/action routing and request context |
| `@nocobase/acl`, auth, data-source-manager | Action permissions, authentication, resource contexts for different data sources |
| `@nocobase/client` | Legacy client, schema components, initializers, schema settings |
| `@nocobase/client-v2` | Modern application, plugin base class, router/settings and built-in UI models |
| `@nocobase/flow-engine` | FlowModel registry, flows/actions, context, model instances and persistence |
| Base plugin, e.g. workflow | Domain behavior and extension registries, e.g. instruction types |
| `@nocobase/build` and CLI | Select package, build client/server, external dependencies, declarations and packaging |

`packages/core` may be absent in an app created from published packages. Inspect the matching installed package's exports/types/source, or retrieve the matching upstream version when needed. Do not pretend the latest remote branch describes an older installed host.

## Lifecycle: registration versus data work

Inspect `server/src/plugin.ts` and `plugin-manager/plugin-manager.ts` for the target version. In the surveyed host, enabled plugins pass through `beforeLoad()` before the loading loop calls `loadCollections()`, `loadAI()`, and `load()`. `install`, `upgrade`, enable/disable, and removal paths have their own lifecycle behavior.

- `afterAdd` / `beforeLoad`: early setup when required by the actual API.
- `load`: register resources, hooks, services, models, and UI integration. Do not assume installation-time database synchronization has already happened here.
- `install`: initialization for first installation; avoid unconditional repeat seeding.
- `upgrade` / versioned migrations: evolve an existing installation without losing user data.
- Enable/disable/removal and application stop/destroy: match the actual host hooks when cleaning up timers, queues, listeners, or interceptors.

Do not invent lifecycle names. The surveyed CLI template still contains `remove()`, while the server Plugin class exposes `beforeRemove()` and `afterRemove()`. Check the PluginManager call sites before relying on any hook from an example or scaffold.

### Restart/reload cleanup & `createAppProxy` traps (NocoBase 2.x)

Checked: `2026-12-13` | Scope: `OrgGem/nocobase-beta`, host `2.2.52`, commits `dfaba5934f` & `8168c73844` | Source: `packages/core/server/src/{plugin.ts,helper.ts,application.ts,cron/cron-job-manager.ts}` | Evidence: source inspection, Vitest unit/integration tests, and live HA Docker (`app1`/`app2`) verification.

- **Dead Plugin methods:** Core `Plugin` (`plugin.ts`) and `PluginManager` **never invoke** `plugin.beforeStop()`, `plugin.beforeUnload()`, or `plugin.beforeDestroy()`. (`plugin-cluster-manager` hot-reload invokes `beforeHotReload()` only.) Always subscribe to application events (`this.app.on('beforeStop', ...)`, `this.app.on('beforeReload', ...)`, `this.app.on('beforeDestroy', ...)`) and mirror cleanup in `beforeDisable()`, `afterDisable()`, and `beforeRemove()`.
- **Both `beforeStop` and `beforeReload` matter:** `app.restart()` emits `beforeStop` then calls `reload()`, while `app.reload()` when not yet started emits `beforeReload` and closes `oldDb` without emitting `beforeStop`. Any timer, pool, or cron job registered during `load()` must be torn down on both events.
- **Timers (`setInterval` / HA lock loops):** Do not start repeating intervals unconditionally in `load()` without stop/reload cleanup — during `upgrade -> reload`, the pre-restart interval survives and fires against the closed `oldDb` (`ConnectionManager.getConnection was called after the connection manager was closed!`). Start intervals in `afterStart` (plus immediately if `await this.app.isStarted?.()` is already true for hot-reload), clear them on `beforeStop`/`beforeReload`/`beforeDestroy`/`beforeDisable`/`afterDisable`, and defensively guard `if (this.db?.closed?.()) return;`.
- **Cron jobs (`app.cronJobManager.addJob`):** Core `CronJobManager` binds `app.on('afterStart', () => this.start())` directly on raw `app` (not `_reinitializable`). If a plugin does not call `this.app.cronJobManager.removeJob(job)` on `beforeStop` and `beforeReload`, the old `CronJobManager` restarts that stale job on `afterStart` after reload (crashing on closed `oldDb` or running duplicate ticks). Also, `addJob()` does not auto-start jobs when `cronJobManager.started === true` — call `if (this.app.cronJobManager.started) job.start();` when scheduling or rescheduling at runtime.
- **`prependListener('beforeStop', handler)` leak:** `createAppProxy` (`helper.ts`) marks `_reinitializable = true` only on `on`, `once`, and `addListener`, **not** `prependListener`. `app.reInitEvents()` (`application.ts`) therefore never removes `prependListener` callbacks across reloads, leaking closures on every restart and triggering `MaxListenersExceededWarning` (core caps `mainApp.setMaxListeners(50)`). When `prependListener('beforeStop', handler)` is needed to drain work before core `db.close()`, tag the callback first:

```ts
(this.handleStop as { _reinitializable?: boolean })._reinitializable = true;
this.app.prependListener('beforeStop', this.handleStop);
this.app.on('beforeReload', this.handleStop);
```

- **Per-Application state (`this.app` Proxy vs `ctx.app` raw instance):** Inside plugin methods, `this.app` is the `Proxy` from `createAppProxy(app)`, whereas Koa/action handlers receive the raw `Application` as `ctx.app`. A `WeakMap<Application, State>` treats `this.app !== ctx.app` as two separate keys, causing background workers started via `this.app` and status/manual actions called via `ctx.app` to diverge silently. Store per-application runtime state on a shared `Symbol.for('<plugin>.<state>')` property of `app` so accesses pass through the Proxy onto the single underlying `Application` instance while staying isolated across multiple `Application` instances in tests.

The surveyed client manager runs all plugins' `beforeLoad()` methods before the `load()` loop. v2 emits a plugin-loaded event in that loop. An imported class is not proof that the corresponding base-plugin instance has loaded. Inspect dependency sorting and runtime registration order where the extension depends on another plugin.

## Server feature contract

For a new endpoint:

1. Decide whether it extends an existing collection resource or creates a standalone resource.
2. Register the resource/action through the appropriate ResourceManager. Check the selected data source; do not assume all requests use `main`.
3. Define the permission model and register only needed ACL actions/snippets.
4. Validate request values, enforce allowed records/fields, and use repository/transaction APIs appropriately.
5. Test the actual resource path with permitted and forbidden identities.

The default response-wrapping middleware wraps object bodies in `{ data: ... }`. With the Axios-style API client, an object is normally read at `response.data.data`; server HTTP-test responses commonly use `response.body.data`. Pagination, streams, buffers, or explicitly unwrapped endpoints differ. Read the handler and wrapping configuration instead of adding another `data` layer speculatively.

## Data evolution

Read applicable migration rules and neighboring migrations. Distinguish:

- Additive collection/field/index definitions that the host upgrade synchronization handles.
- Renames, drops, type changes, backfills, changed constraints, and stored-setting transformations that need an explicit migration.

Use `src/server/migrations/` and verify migration phases, transactions and `DataTypes` in the installed database package. Do not call `sync({ force: true })` or `install -f` to fix a plugin update. Enabling/upgrading against a live instance is a separate operation from building an archive.
