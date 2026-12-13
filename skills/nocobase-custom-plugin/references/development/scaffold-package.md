# Scaffold and package setup

[Knowledge index](../index.md) | [Category index](index.md)

## Select the correct project root and scaffold

For the surveyed Yarn source tree, `yarn pm create <package-name>` delegates to the host plugin generator. Inspect its help/source before invoking it on another release. A managed CLI source app may offer `nb scaffold plugin`; that is a separate tooling mode, not a prerequisite for an existing Yarn checkout.

The local generator resolves `packages/plugins/<package-name>` from the current working directory, copies the installed template, regenerates TypeScript path configuration, and invokes `yarn postinstall`. It is not a folder-only operation. Review the resulting changes and preserve unrelated local state. Do not run it over an existing plugin or force recreation during an update.

For new custom code, choose the scope/directory required by the owning repository. Unscoped packages use `packages/plugins/plugin-<name>`; scoped packages normally map to `packages/plugins/@<scope>/plugin-<name>`. The `@nocobase` namespace is generally upstream-owned in the surveyed fork; read its rules before choosing a destination.

## Standard dual-client structure

Reuse the actual scaffold; this tree explains responsibilities rather than requiring empty directories:

```text
plugin-example/
  package.json
  client.js, client-v2.js, server.js       # root runtime shims
  client.d.ts, client-v2.d.ts, server.d.ts # declarations, if supplied
  build.config.ts                         # only for a demonstrated build need
  src/
    index.ts                              # server export in the surveyed scaffold
    client/
      index.tsx, plugin.tsx, locale.ts
      components/, initializers/, settings/, __tests__/   # as needed
    client-v2/
      index.tsx, plugin.tsx, locale.ts
      components/, models/, __tests__/    # as needed
    server/
      index.ts, plugin.ts
      collections/, actions/, services/, migrations/, __tests__/  # as needed
    shared/                              # runtime-neutral code only, if needed
    locale/en-US.json, locale/zh-CN.json
  dist/                                  # generated, never edit as source
```

Server-only or single-client plugins should expose only the runtime entries they actually implement. Do not remove an existing entry when the task requires backward compatibility.

Typical root shims:

```javascript
// client.js
module.exports = require('./dist/client/index.js');
// client-v2.js
module.exports = require('./dist/client-v2/index.js');
// server.js
module.exports = require('./dist/server/index.js');
```

Each `src/<runtime>/index.ts` or `.tsx` exports the appropriate plugin class, usually `export { default } from './plugin'`. Preserve additional public exports used by downstream plugins. A root `client-v2.js` is significant: the surveyed builder skips that client when its shim is absent, even if `src/client-v2` exists.

## Manifest decisions

Use the installed template plus the repository's successful custom-plugin manifest. A reasonable shape for the surveyed fork is:

```json
{
  "name": "plugin-example",
  "displayName": "Example",
  "displayName.zh-CN": "示例",
  "description": "A description of the plugin capability",
  "version": "0.1.0",
  "license": "Apache-2.0",
  "main": "dist/server/index.js",
  "keywords": ["NocoBase"],
  "files": ["dist", "client.js", "client-v2.js", "server.js"],
  "nocobase": {
    "supportedVersions": ["2.x"],
    "editionLevel": 0
  },
  "peerDependencies": {
    "@nocobase/client": "2.x",
    "@nocobase/client-v2": "2.x",
    "@nocobase/flow-engine": "2.x",
    "@nocobase/server": "2.x"
  }
}
```

This is a shape example, not a compatibility or licensing declaration to copy blindly. Use the project's chosen license, independently version the plugin, include only actual host dependencies, and narrow supported versions to the required API floor. A `2.x` declaration is not evidence of working on every 2.x release. Validate the metadata shape against the installed plugin manager; metadata representations differ across releases/examples.

- Match `name` to the workspace, command argument, plugin identity and i18n namespace; verify any alias separately.
- `main` must resolve to a packaged server entry. Additional `exports`/declaration fields should describe real files and preserve existing consumers.
- Include emitted assets, locale files and required shims in `files`. Include `src` only if that is the repository's distribution policy. Do not ship environment files or runtime data.
- Keep host-shared packages such as React, NocoBase core and required base-plugin APIs compatible with the host. List required base plugins as appropriate peer dependencies; the surveyed server sorts plugins using peer-dependency names.
- Inspect the actual builder's external list and bundled `dist/node_modules` before deciding how a third-party server dependency ships. Manifest category alone does not prove presence or absence in the archive.
- Do not add plugin-local `types` or `devDependencies` to the OrgGem fork without a concrete need; its convention uses runtime peers. This is a fork rule, not a universal npm prohibition.
- `--no-dts` can leave declaration shims pointing to absent generated declarations. Either build/ship valid declarations when required, or accurately report runtime-only artifact coverage.

## Updating an existing custom plugin

Start from its current manifest, entries and stored data contract. Identify changes to imports/public exports, base-plugin APIs, model/flow keys, action parameters, migrations, dependencies and archive contents. Keep the plugin's own semantic version independent of the host version. Do not add a version bump, publish, install, or enable operation unless it belongs to the requested delivery.

For a v1-to-v2 addition, preserve the existing v1 entry and exports when dual support is requested. Add the v2 shim/source/build expectations and test both runtime integrations separately.
