# Client v1 and client-v2

[Knowledge index](../index.md) | [Category index](index.md)

## Runtime selection

| Concern | Legacy client v1 | Modern client-v2 |
| --- | --- | --- |
| Source entry | `src/client/index.ts(x)` | `src/client-v2/index.ts(x)` |
| Plugin base import | `@nocobase/client` | `@nocobase/client-v2` |
| UI integration | React, Formily, `SchemaComponent`, schema initializers/settings | React, FlowEngine, FlowModel subclasses, flows/actions/context |
| Browser artifact | `dist/client/index.js` through `client.js` | `dist/client-v2/index.js` through `client-v2.js` |
| Remote loading in surveyed host | `pm:listEnabled` | `pm:listEnabledV2` |

Do not equate NocoBase 2.x with client-v2-only. The surveyed legacy Plugin inherits the v2 base Plugin and can expose FlowEngine, while legacy UI still relies on schema registries. Determine the actual consumer rather than classifying a file from a single symbol.

For a new plugin, use the runtime(s) the user needs. For an update, preserve existing behavior by default. For a migration, inventory the old feature's UI placement, permissions, saved settings and persistence before selecting v2 counterparts.

## v1 integration

Read the host's `application/Plugin.ts`, `SchemaComponent` APIs and initializer/settings managers. Typical extension points include:

- `app.addComponents` to expose a React component under a schema component key.
- `schemaInitializerManager.add` / `addItem` for insertion menus.
- `schemaSettingsManager.add` / `addItem` for schema editing controls.
- Existing routing/settings APIs appropriate to that host version.

Minimal registration pattern, assuming the local component already exists:

```typescript
import { Plugin } from '@nocobase/client';
import { ExamplePanel } from './components/ExamplePanel';

export default class ExampleClient extends Plugin {
  async load() {
    this.app.addComponents({ ExamplePanel });
  }
}
```

Registration alone does not display a component. Connect it to a schema/initializer or route and verify the insertion/rendering path. A named component override only affects consumers that resolve that name; a direct import or already captured component may bypass it.

## v2 integration

Import Plugin and appropriate base UI models from `@nocobase/client-v2`; use `@nocobase/flow-engine` for engine capabilities. Plain routes and settings pages do not automatically need a custom FlowModel. Use a model when integrating into configurable block/field/action menus and persistent UI configuration.

Minimal registration pattern, assuming the model is exported by the local module:

```typescript
import { Plugin } from '@nocobase/client-v2';
import { ExampleBlockModel } from './models/ExampleBlockModel';

export default class ExampleClientV2 extends Plugin {
  async load() {
    this.flowEngine.registerModels({ ExampleBlockModel });
  }
}
```

For heavier features, inspect `registerModelLoaders` and its `loader`/`extends` contract; exported model shape and parent metadata affect discovery. Model registration, `Model.define(...)` metadata, parent-model selection and flow/event registration are distinct parts of a visible working block. Follow a current example for the exact base class, `registerFlow` shape and event.

The surveyed settings manager supports `addMenuItem` plus `addPageTabItem` with a `componentLoader`. Verify the method signature, the parent menu key and the ACL snippet against the host; do not copy a v1 settings API unchanged.

Use plugin/FlowEngine context for API, translation and other host facilities. Some React-backed context values are only available after rendering; do not assume they exist during `load()`. Clean up listeners or interceptors using the lifecycle actually offered by the host. Avoid adding app-wide wrappers or DOM patches when a supported component/model extension is sufficient, without imposing a blanket ban on providers that an existing v1 integration legitimately requires.

## Dual-runtime boundary

- Never import `@nocobase/client` into v2 code. Audit imports transitively, including `../client/...` helpers and base-plugin `/client` entries.
- Share pure types, validation, constants and transport-neutral helpers through a neutral module. Do not move runtime-dependent code into `shared` merely to hide a forbidden import.
- Register each runtime's plugin/registry independently. Registering a workflow instruction in v1 does not populate the v2 registry or implement the server executor.
- Confirm base-plugin `/client-v2` exports exist before using them. The legacy `/client` export is not a compatibility fallback for v2.
- Existing saved schema keys and FlowModel `use` names need deliberate compatibility handling; renaming a class or registry key can break stored configurations.

Use the plugin's i18n helpers and namespace. Add user-facing labels/errors to `en-US` and `zh-CN`, plus other project-supported languages when relevant. Prefer Ant Design v5 where the project uses it; preserve keyboard navigation and semantic labels.

## Modern client URL routing & entry modes (`CONTEXT.md`)

Keep these routing concepts distinct when configuring or debugging client URLs (`CONTEXT.md` & `ADR-0001`):

- **App public path** (`APP_PUBLIC_PATH`, default `/`): base URL path where NocoBase is mounted (may differ from site root `/`).
- **Modern client prefix** (`APP_MODERN_CLIENT_PREFIX`, default `v`): single URL segment under the app public path where the modern client runs (`window.__nocobase_public_path__`, e.g. `/nocobase/v/`).
- **Modern client build directory** (`dist/client/v/`): fixed internal asset output folder; intentionally decoupled from `APP_MODERN_CLIENT_PREFIX` so changing the prefix at runtime requires no rebuild.
- **App client entry modes** (apply only to client HTML document entry requests, never to `/api`, websockets, uploads, `dist`, or plugin-static assets):
  - **Legacy-default:** app public path opens legacy client; modern client stays at its prefix.
  - **Modern-default:** app public path hands off to the modern client public path; legacy deep links (`/admin`, `/signin`) remain valid (legacy and modern deep links are not 1-to-1).
  - **Modern-only:** legacy client document entries hand off to the modern client public path (in dev, legacy dev server is also skipped).

When embedding plugin settings or modals inside legacy v1 schema settings (e.g. `plugin-block-embed-settings`), explicitly capture `const acl = useACLContext()` and wrap modal/portal children in `ACLContext.Provider` when rendering outside the normal route tree so permission filtering (`aclSnippet`) is preserved.

### Dual-runtime redirect parity & heavy-list UI patterns

Checked: `2026-12-13` | Scope: `OrgGem/nocobase-beta`, `plugin-workflow-portainer@0.7.4` (`dfaba5934f`) | Evidence: Vitest client-v2 tests and live v1/v2 Playwright verification.

- **Preserve the active runtime on redirects and cross-tab links:** Never hardcode `/admin/...` or `/v/admin/...` when redirecting deprecated settings paths or linking to another settings tab in a dual-runtime plugin. Resolve the active runtime prefix from the current pathname/router basename (e.g. `workflowRoutes.ts` in `plugin-workflow-portainer`) so v1 users stay in `/admin/...` and v2 users stay in `/v/admin/...`.
- **Paginate and clamp heavy external-API tables:** For tables backed by remote APIs (containers, images, logs), paginate and filter server-side with a compact default page size (e.g. `10`), defer or batch expensive per-row enrichment (such as live stats) separately from the primary list load, and clamp tall multi-line cell content (~3 lines) with explicit row expansion or "Show more" controls.

## Validate the runtime the user will open

Check the host's router basename, mount prefix, plugin-manager response and loaded bundle. Reverse proxies, `APP_PUBLIC_PATH` and `APP_MODERN_CLIENT_PREFIX` change the complete URL. A blank page is not automatically a v1/v2 URL mistake: inspect entry loading, browser errors, permissions and registration before diagnosing.

For dual support, exercise the actual feature in both clients. Test rendering and settings persistence, then reload a saved page. A successful v2 build does not demonstrate legacy behavior or a successful migration of existing pages.
