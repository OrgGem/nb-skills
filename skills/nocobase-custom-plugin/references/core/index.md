# Core foundations

[Knowledge index](../index.md) | [Function lookup](../symbols.md)

**Ownership: NocoBase core — read/search/reference only. Do not modify or upgrade core source, manifests, installed copies or package versions.** Implement supported extensions in custom plugins. Updating these knowledge pages is separate from changing the framework implementation.

| Topic | Read for |
| --- | --- |
| [Architecture/lifecycle](architecture.md) | Application, PluginManager, startup and data evolution |
| [Resources/actions](resources.md) | Endpoint registration, middleware and action lookup |
| [Database](database.md) | Collections, repositories and persistence operations |
| [Auth/ACL](security.md) | Authenticator types, role/action permission constraints |
| [Data sources](data-sources.md) | Source factories, instances and request selection |

Typical request investigation: source selection -> authentication/ACL -> resource/action -> repository -> response wrapper. Confirm the actual middleware order in the current host rather than treating this conceptual list as execution order.
