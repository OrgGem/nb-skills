# Authentication and action authorization

[Knowledge index](../index.md) | [Category index](index.md)

Search terms: auth, authentication, login, authenticator, ACL, permission, role, snippet, forbidden, 401, 403

Coverage: source-oriented overview and function locations, checked 2026-11-10 against NocoBase 2.2.40 / OrgGem commit `ef97a486a689`. Full runtime behavior is not certified; verify the active version and public exports before implementation.

## Overview

Authentication identifies a request; ACL determines allowed actions and their constraints. Base auth/ACL plugins connect these core services to persistent configuration and UI. UI menu visibility does not enforce server access.

## Main functions

Names below are lookup labels, not complete TypeScript signatures. Follow the source link for parameters, overloads, return types, implementation and nearby comments.

| Function | Purpose / input-output notes | Detailed source |
| --- | --- | --- |
| `AuthManager.registerTypes` | Type name and AuthConfig -> authenticator-type registry; this does not itself configure a provider instance. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/auth/src/auth-manager.ts#L120) |
| `AuthManager.get` | Authenticator name and request context -> authenticator instance; resolves built-in or stored configuration. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/auth/src/auth-manager.ts#L143) |
| `ACL.define` | Role definition -> ACLRole; inspect existing role state and lifecycle when defining permissions. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/acl/src/acl.ts#L178) |
| `ACL.can` | Role(s), resource and action -> CanResult or null, including constraints; not merely a boolean grant. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/acl/src/acl.ts#L237) |
| `ACL.allow` | Resource, action(s), optional condition -> allow rule; scope narrowly and inspect condition semantics. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/acl/src/acl.ts#L366) |
| `ACL.registerSnippet` | Snippet metadata/actions -> named permission group; registration alone is not proof a particular user has permission. | [definition](https://github.com/OrgGem/nocobase-beta/blob/ef97a486a689185cc2627f7c6ef98777d19ca85f/packages/core/acl/src/acl.ts#L470) |

## Extension and review notes

Preserve returned row/field restrictions when composing custom actions. Never use a global logged-in allow rule to bypass failed tests. For OIDC/provider changes inspect the actual base-auth/provider code and test credential/token handling separately; generic auth registration is not full OIDC expertise.

## Local source

Paths are relative to the active NocoBase source root. Use local source first; the GitHub links preserve the surveyed revision.

- `packages/core/auth/src/auth-manager.ts`
- `packages/core/acl/src/acl.ts`

## Related topics

- [Action execution](resources.md)
- [Base auth and ACL navigation](../base-plugins/index.md)
- [Allowed and denied HTTP tests](../validation/test-review-fix.md)
