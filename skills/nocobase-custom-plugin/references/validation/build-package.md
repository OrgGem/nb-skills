# Targeted custom-plugin build and validation

[Knowledge index](../index.md) | [Category index](index.md)

## Before running commands

Read the host scripts, package manager, lockfile and installed Node/Yarn requirements. Confirm the target's exact `package.json.name` and its workspace location. Inspect the plugin's `build.config.*` and npm lifecycle scripts before executing a build or pack. Do not introduce a competing lockfile or install a global CLI when the existing workspace tooling suffices.

In the surveyed CLI, an empty package selection invokes a broad clean/build. Always supply the exact target for a custom-plugin task. An unmatched package can print a warning and return without a build; exit zero alone is insufficient.

## Related tests, lint and TypeScript

Use the repository's existing testing approach. For the OrgGem fork:

```powershell
yarn test packages/plugins/plugin-example/src/server/__tests__/feature.test.ts --run
if ($LASTEXITCODE -ne 0) { throw 'Server test failed' }
yarn test packages/plugins/plugin-example/src/client-v2/__tests__/feature.test.tsx --run
if ($LASTEXITCODE -ne 0) { throw 'Client test failed' }
```

Run server tests sequentially, against an isolated test database/configuration. Do not run a suite that might reset a live database. No matched tests is not a pass.

For server actions, use actual ResourceManager/HTTP integration where routing, response wrapping or ACL matters. Test anonymous or ungranted access, allowed access, and row/field constraints relevant to the feature. Direct handler mocks are useful for logic but cannot establish those contracts.

Run `yarn eslint --fix` on touched supported source files as required by the repository. In PowerShell pass a file array as separate arguments (`yarn eslint --fix @touchedFiles`), not a single joined string. Inspect the resulting diff.

Use an existing focused typecheck or a suitable temporary project/configuration for semantic diagnostics. Preserve the host's compiler options and dependency context. `transpileModule`, esbuild and a successful `--no-dts` bundle are not semantic TypeScript checks. If a compiler/declaration mismatch prevents checking, report the blocker rather than suppressing errors or declaring types clean.

## Build the named plugin

For the surveyed Windows fork, from the repository root in PowerShell:

```powershell
yarn nocobase build plugin-example --no-dts
if ($LASTEXITCODE -ne 0) { throw 'Plugin build failed; do not package stale dist output' }
```

Use the actual full name for a scoped package. This command can bootstrap `@nocobase/build`; it is a targeted plugin build, not a guarantee that no build-tool output changes. Avoid patching core build source as a shortcut around a plugin error.

The surveyed CLI runs `generateAppDir()` before command dispatch. It sets `APP_PACKAGE_ROOT` to the resolved `@nocobase/app` package or, in its applicable development branch, a `.app-dev` copy under the storage path; a preset `APP_PACKAGE_ROOT` is overwritten. It then calls `buildIndexHtml()`, so host HTML can change before the requested command runs. Unless `NOCOBASE_EXTRACT_CLIENT_ASSETS` is exactly `true`, an existing `APP_PACKAGE_ROOT/dist/client/index.html` causes this initial call to create or refresh `index.html.tpl` when needed and rewrite `index.html` using the current environment. The named build later calls `buildIndexHtml(true)`, which recreates the template from the existing index and rewrites the index.

These are host-generated app artifacts, even for a named plugin build. If they must remain untouched, use an isolated checkout with an independently resolved `@nocobase/app` package and, where the development branch applies, separate `.app-dev` storage/output. Verify the paths that the CLI will actually resolve and the target host's environment before invoking the CLI; setting `APP_PACKAGE_ROOT` alone does not isolate them.

PowerShell is the known working shell for this fork; a bash bootstrap failure is not automatically a plugin-source defect. Do not generalize the shell requirement to Linux projects.

Inspect build logs for the selected plugin and each intended runtime. The surveyed builder:

- Builds `client` and `client-v2` separately when the corresponding root shim exists.
- Requires a matching `src/<runtime>/index` when a client shim exists.
- Compiles server-side source and copies supported non-code resources to `dist`.
- Externalizes host dependencies and may bundle other server dependencies under `dist/node_modules`.
- Writes `dist/externalVersion.js`.

If changing entries/assets or deleting source, look for obsolete output that an incremental build retained. Clean only a verified generated path belonging to the target plugin when necessary; never clean the repository broadly to satisfy a one-plugin task.

## Inspect output before packing

Check nonempty files for all intended lanes and compare with the just-completed build:

- `dist/server/index.js` or the plugin's actual server entry.
- `dist/client/index.js` when v1 is exposed.
- `dist/client-v2/index.js` when v2 is exposed.
- Root client/server shims and their referenced files.
- Corresponding `dist/locale/*.json`, migrations, static assets and bundled dependencies required by this plugin.
- `dist/externalVersion.js` for the standard builder.
- Declaration targets if type declarations are part of the promised package API.

Use `inspect_plugin.py --artifacts` to catch standard missing-output errors. It checks structure, not the build exit code or freshness. Inspect custom build outputs directly when the layout differs.

## Pack using the project's workflow

The OrgGem fork uses `npm pack` from the plugin directory after a successful build:

```powershell
Push-Location packages/plugins/plugin-example
try {
  npm pack
  if ($LASTEXITCODE -ne 0) { throw 'Plugin packaging failed' }
} finally {
  Pop-Location
}
```

Use the actual generated filename; do not guess scoped npm filenames or reuse an old archive. Inspect it with `tar -tf <actual-file.tgz>` and `inspect_plugin.py --archive <actual-file.tgz>`. Check the packaged manifest, entry targets, locale/assets, dependency payload, and unwanted files.

The host may also offer `yarn nocobase tar <name>` or a supported build `--tar` option. These are alternative packaging routes, not interchangeable by assumption: the surveyed native tar builder packs paths at archive root, while `npm pack` normally prefixes them with `package/`. Select the route required by the consumer and verify archive import/installation separately when requested.

No registry publication, plugin enablement, upgrade command, service start/restart, or database mutation is necessary for a build-and-pack-only request.

## Evidence to return

Report the package/version, intended client(s), named build exit status, tests/lint/typecheck actually performed, archive path and contents checked. State missing evidence explicitly: declaration compatibility, clean installation, browser interaction, external integrations, deployment, etc. A read-only inspection of existing `dist` proves neither a fresh build nor runtime functionality.
