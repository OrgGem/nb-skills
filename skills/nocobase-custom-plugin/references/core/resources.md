# Resources, actions and middleware

[Knowledge index](../index.md) | [Category index](index.md)

Search terms: API, endpoint, route, resource, action, 404, response envelope, middleware

Coverage: source-oriented overview and function locations, checked 2026-11-10 against NocoBase 2.2.40 / OrgGem commit `ef97a486a689`. Full runtime behavior is not certified; verify the active version and public exports before implementation.

## Overview

An HTTP request reaches a named resource and action through the host middleware pipeline. The handler registry and resource definitions are separate objects. Middleware order determines which authentication, data-source and permission state a handler receives.

## Main functions

Names below are lookup labels, not complete TypeScript signatures. Follow the source link for parameters, overloads, return types, implementation and nearby comments.

| Function | Purpose / input-output notes | Detailed source |
| --- | --- | --- |
| `ResourceManager.define` | Resource options -> resource instance; creates/replaces the named resource. Do not redefine a base resource merely to add behavior. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/resourcer/src/resourcer.ts#L215) |
| `ResourceManager.registerActionHandlers` | Name-to-handler map -> registry updates; alone it does not create a callable resource. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/resourcer/src/resourcer.ts#L256) |
| `ResourceManager.registerPreActionHandler` | Action key, handler, ordering options -> pre-action registration. A resource-specific key replaces the global action's pre-action list for that resource, including ACL association-value checks; it is not additive. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/resourcer/src/resourcer.ts#L280) |
| `ResourceManager.use` | Middleware(s) and ordering options -> middleware pipeline registration. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/resourcer/src/resourcer.ts#L326) |
| `ResourceManager.getAction` | Resource/action names -> Action; useful for tracing resolution. Marked internal in this source, not a default custom-plugin extension API. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/resourcer/src/resourcer.ts#L311) |

## Extension and review notes

Check resource existence, registration timing, scoped versus global action keys, request data source, ACL and response wrapping. Follow the actual HTTP path in a regression test; a direct handler call misses routing/middleware failures.

## Local source

Paths are relative to the active NocoBase source root. Use local source first; the GitHub links preserve the surveyed revision.

- `packages/core/resourcer/src/resourcer.ts`

## Related topics

- [Extension recipes](../development/extension-override.md)
- [Auth and ACL](security.md)
- [Data-source selection](data-sources.md)
- [Tests and debugging](../validation/test-review-fix.md)
