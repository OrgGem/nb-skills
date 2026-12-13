# Client runtimes

[Knowledge index](../index.md) | [Function lookup](../symbols.md)

- [Runtime guide](runtimes.md): identify the entry, implement settings/routes, preserve both clients and plan migration.
- [v1 function map](v1.md): named components, schema initializers and schema settings.
- [v2 function map](v2.md): model registration, loaders, metadata, flows and instance replacement.

Start from the file and its actual consumer. A legacy Plugin can expose FlowEngine; a relative import into a v2 file can still drag in a forbidden v1 dependency.
