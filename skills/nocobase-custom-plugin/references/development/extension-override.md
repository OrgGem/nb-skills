# Check, extend, and override upstream behavior

[Knowledge index](../index.md) | [Category index](index.md)

## Investigate the actual call path

Before choosing an override, write down: **definition -> public export -> registration -> lookup/caller -> lifecycle -> expected behavior**.

Search narrowly first, using CodeGraph when `.codegraph/` exists at the repository root and `rg` otherwise:

```powershell
# When .codegraph/ exists (returns verbatim source + callers/callees/impact):
codegraph explore "TargetSymbol"
codegraph callers TargetSymbol
codegraph impact TargetSymbol

# Fallback or text/test grep:
rg -n 'TargetSymbol' packages/core/<module>/src packages/plugins/<base-plugin>/src
rg -n 'export.*TargetSymbol|register.*TargetSymbol|TargetSymbol\(' <relevant-source-directories>
rg -n 'TargetSymbol' <matching-test-directories>
```

Inspect the package manifest and public index as well as the implementation. A symbol visible under `src` may not be a supported package export. Test the installed version's entry rather than importing a private `src` file to bypass its public surface.

Answer the questions that determine whether the extension will work:

- Is this server, v1, v2, or runtime-neutral code?
- Is the function an exported API, a class method, a registered handler, a closure, or a private implementation detail?
- Does the caller look it up on each use, capture it during initialization, or instantiate its class once?
- Does a registry merge, replace, reject duplicates, or cache instances? Which names are persisted?
- When is the owning plugin available, and when must the new registration occur?
- What does the original preserve: permissions, transactions, `this`, return type, thrown errors, async behavior, side effects, cleanup?
- Which existing test demonstrates the contract, and which new regression proves the custom behavior?

## Choose the extension with the smallest necessary scope

| Mechanism | Good fit | Check before use |
| --- | --- | --- |
| Configuration, registry, event/hook | Add a field, storage engine, workflow instruction, UI component, or model | Exported API, registration key, base-plugin availability, duplicate behavior |
| Resource-manager middleware | Add validation or augment one existing action | Correct resource/action and data source, middleware ordering, ACL context, `await next()` semantics |
| Subclass plus new registry key | Add a specialized UI model or domain implementation | Overridable method, base behavior, selection/discovery and new key |
| Subclass registered under existing key | Intentionally change all consumers of one registered class | Blast radius, load order, instantiated objects, saved identifiers |
| Typed wrapper around a public function | Extend a supported callable while preserving its contract | Binding, arguments, result/error behavior, consumers that captured the old callable |
| Private/prototype monkey patch | Exceptional version-specific workaround | No viable public seam, tested version boundary, repeated-load behavior, rollback |

Core and official/base plugins are read-only within this skill. Do not patch their source, manifests or installed copies, or change their package versions to work around a custom-plugin defect. If no safe extension exists, explain the missing seam and the limitation; implement only a supported solution inside the custom plugin. A knowledge correction about an upstream API does not authorize changing that API's implementation.

## Server: resources, middleware, and handlers

The surveyed ResourceManager stores global/scoped action handlers separately from resources. `define({ name, actions })` constructs a resource; `registerActionHandlers()` only fills the handler registry. Resource construction copies handlers into actions, so a late registry overwrite is not necessarily a replacement of an already created Action.

For a new resource, define it once and keep its own actions/ACL scoped. For an existing collection resource, avoid calling `define` again: it replaces the resource map entry and can discard its configured behavior. Prefer filtered resource-manager middleware or an appropriate resource/action extension API after checking its lifecycle.

In the surveyed manager, resource-specific pre-action handlers replace the global pre-action list for that resource/action; they are not combined. For example, registering `orders:update` suppresses the global `update` pre-action handlers for orders. When ACL is enabled, that includes `checkChangesWithAssociation`, which checks and sanitizes association values based on permissions. The main ACL middleware is separate and is not itself removed by this registration.

To add validation without replacing the global pre-action list, filter resource-manager middleware by action:

```typescript
this.app.resourceManager.use(
  async function validateOrderUpdate(ctx, next) {
    const { resourceName, actionName } = ctx.action;
    if (resourceName === 'orders' && actionName === 'update') {
      await validateCustomOrderUpdate(ctx);
    }
    await next();
  },
  { tag: 'plugin-example-order-validation', after: 'acl' },
);
```

This fragment assumes a real `orders:update` resource and a typed local `validateCustomOrderUpdate` function. `app.resourceManager` is the main data source's manager; use the intended data source's manager for other sources. In the surveyed host, `after: 'acl'` places validation after the main ACL middleware, when enabled, while manager middleware still runs before resource/action middleware and pre-action handlers, including association sanitization. Verify these ordering and permission-state assumptions in the target version. Preserve the base action's constraints; a custom handler that calls the repository directly may bypass checks formerly performed by the base action.

Never replace an unqualified global action such as `update` to fix only one resource. Test both the intended resource and an unrelated one to bound the override's effect.

## Base plugin: use its domain registry

Workflow is a useful concrete example. The surveyed server workflow plugin exposes `registerInstruction`, and `plugin-workflow-aggregate` obtains the workflow instance through `app.getPlugin` and registers its instruction. The client-v2 workflow plugin has a separate instruction registry. Read the base class and executor/serialization contract before adding a node.

Generalize the investigation method, not the API name: storage, authentication, fields, and workflow plugins expose different registries. Declare the required base plugin and verify server and client loading independently. Optional dependencies need explicit degraded behavior; do not silently ignore a missing required plugin with optional chaining.

## v1: replace the registry consumer, not an arbitrary import

For schema-based components, a custom component registered under a fresh key is usually the narrowest solution. Use the matching initializer/settings APIs to make it available. If deliberately replacing an existing component name, inspect `addComponents`/`getComponent`, current consumers and ordering. Existing direct imports and rendered instances may not be affected.

Follow the same reasoning for schema settings and initializer items: add or update the specific item rather than replacing the whole manager. Preserve saved schema attributes and translation/permission bindings.

## v2: extend a class and choose its registration identity

Read the exported base model and override only the method required. Conceptual pattern, using an implemented local component:

```tsx
import { IconFieldModel } from '@nocobase/client-v2';
import { CustomIconPicker } from '../components/CustomIconPicker';

export class PluginIconFieldModel extends IconFieldModel {
  render() {
    return <CustomIconPicker {...this.props} />;
  }
}
```

In the custom plugin, choose intentionally:

```typescript
// New model identity: configure the applicable field/menu to select it.
this.flowEngine.registerModels({ PluginIconFieldModel });

// Alternative: replaces this registry identity for subsequent lookups.
this.flowEngine.registerModels({ IconFieldModel: PluginIconFieldModel });
```

These are alternatives, not two registrations to run together. The surveyed `registerModels` overwrites a same-name constructor and adjusts its class name; it does not retrofit previously instantiated models. Account for async loaders and the time the target model is first instantiated. Avoid reusing one constructor under several identities without verifying consequences.

`replaceModel(uid, ...)` is an instance/persistence operation, not a harmless alias for registering a class. The surveyed implementation destroys the old model while replacing it. Do not use it for a global override without investigating persistence, submodels and lifecycle effects.

Preserve inherited metadata/flows where required. Adding a flow key and overriding an existing flow key have different effects; inspect flow-registry inheritance/merge rules. Test existing stored configurations as well as newly created ones.

## Regression evidence

For an override, verify the original behavior outside the changed case, the intended new case, and the lifecycle/ordering assumption that makes the override active. Add permission tests for server changes and rendering/persistence tests for model or schema changes. For version-specific workarounds, document the exact source seam and a removal condition rather than presenting them as stable public APIs.
