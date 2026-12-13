# OrgGem NocoBase fork profile

[Knowledge index](../index.md) | [Category index](index.md)

Apply only after identifying `OrgGem/nocobase-beta` or the user's `D:/Git/nocobase-beta-port` checkout. Read its current rules (`AGENTS.md` and `AGENTS.local.md`); this file is a surveyed profile, not authority over future repository instructions.

Survey baseline: refreshed 2026-11-17, branch `main`, HEAD `d1de0537e756002c8778c5970611d1c8f8c83220` (initial survey `ef97a486a689`), server package `2.2.40`; rechecked 2026-11-29 at HEAD `80fa4ca378` with server/workflow/AI packages `2.2.52`. Recheck these facts on each task.

## Local conventions & commit-scope guard (`AGENTS.local.md`)

- Custom plugins use unscoped `packages/plugins/plugin-*` directories and may be updated within the assigned task. Core (`packages/core/**`) and scoped official/base plugins (`packages/plugins/@nocobase*/**`) are read-only; do not modify or upgrade them unless explicitly instructed by the user in that turn.
- `AGENTS.local.md` and `.git/fork-scope/` strictly enforce commit paths. Every agent-created commit may touch ONLY:
  - `packages/plugins/plugin-*/**` (unscoped custom plugin code, tests, and plugin-scoped docs)
  - `docker/production-ha/**`
  - `k8s/**`
  - `.github/workflows/custom-plugins-build.yml` (explicit single-file workflow exception)
- Always run `git diff --cached --no-renames --name-only` before committing. Preserve unrelated working-tree edits and user staging. Never use `--no-verify` or modify hooks.
- Local agent customizations and indexes (`.agents/`, `.claude/`, `.codegraph/`, `.gemini/`) are excluded via `.git/info/exclude` or `.gitignore`. Never stage or commit them in the NocoBase fork, and never edit the root `.gitignore` to ignore local tooling. Shared NocoBase skills live in the standalone sub-repo `OrgGem/nb-skills` mounted at `.agents/nb-skills`.
- Use PowerShell from the repo root: `yarn nocobase build <actual-package-name> --no-dts`; then `npm pack` from the plugin directory only after build verification (`dist/server/index.js`, expected client lane bundle(s), `dist/locale/*.json`, `dist/externalVersion.js`).
- Match the established custom manifest shape (`plugin-user-memory/package.json`): top-level `name`, localized `displayName*` (top-level, not nested under `nocobase`), `description`, independent `version`, `license`, `main`, `keywords`, `files`, `nocobase.supportedVersions`, `nocobase.editionLevel`, and runtime `peerDependencies` (avoid top-level `types`, `devDependencies`, or test-only peers like `@nocobase/test` unless required).
- For `prepack` asset-copy scripts in `package.json`, prefer cross-platform Node (`node -e "fs.cpSync(...)"`) rather than Windows-only `powershell -Command`.
- Follow current TypeScript, Ant Design v5, a11y and i18n rules. Avoid `any`, fire-and-forget `void`, and async IIFEs in event handlers. Add `en-US` and `zh-CN` strings (plus `vi-VN` where the plugin already ships Vietnamese locales).
- Run related tests after source edits. Server tests must run sequentially (`yarn test <file>`). Run `yarn eslint --fix` on touched files before reporting completion.
- After finishing a **new feature** on a plugin (tests, lint, and build/pack complete), always ask the user for confirmation before installing the built plugin into the running Docker NocoBase instance; once approved, install/update it safely (rolling app restart, never `down -v`) and verify both Backend API (live HTTP + container logs) and UI via **Playwright Headless Chrome** (`chromium.launch({ channel: 'chrome', headless: true })`) injecting the existing NocoBase CLI `accessToken` from `~/.nocobase/config.json` into `localStorage.NOCOBASE_TOKEN` on `http://localhost:13000` without touching the user's personal Chrome window or calling `auth:signOut` (see `.agents/rules/playwright-ui-test.md`).
- For additive database definitions, `yarn nocobase upgrade` automatically syncs new collections/columns/indexes; existing-data or destructive/altering schema changes require a migration under `src/server/migrations/` importing types from `DataTypes`.

## CI release & cross-plugin build rules (`custom-plugins-build.yml`)

- Pushing `packages/plugins/plugin-*/**` on `main` triggers `.github/workflows/custom-plugins-build.yml`, which builds on Windows (`Node 22`, `yarn@1.22.22`), creates immutable git tag & GitHub release `<plugin>@<version>`, and publishes to npm.
- **Immutable tag rule:** If `<plugin>@<version>` already exists on git with different source under `packages/plugins/<plugin>`, CI fails with a version conflict. Bump `package.json.version` whenever shipping source changes to an already-tagged plugin version.
- **Cross-plugin build order:** When custom plugin B imports server exports from custom plugin A at build time, A must be built first (for example, `yarn nocobase build plugin-git-manager --no-dts` before building `plugin-workflow-git-review`).

## Useful source examples, with bounded trust

See [the custom-plugin catalog](../custom-plugins/index.md) for 15 editable reference plugins and their navigation cards:

- `plugin-user-memory/package.json`: clean custom manifest shape and dual-client runtime shims.
- `plugin-workflow-git-review`: dual-runtime workflow instructions, modern `FieldsetLoader` / settings UI, manual approval task type, and dual-client collection metadata registration.
- `plugin-custom-llm`: custom LLM & embedding provider built against `@nocobase/plugin-ai` 2.2.x (host now 2.2.52; re-verify provider contracts before relying on alignment).
- `plugin-data-source-mssql`: external `SequelizeDataSource` registration, schema introspection, and selective collection loading.
- `plugin-block-embed-settings`: FlowModel block in `client-v2` + `ACLContext` preservation in `client` modal schema settings.
- `plugin-file-search/src/server/plugin.ts`: handler registration plus explicit standalone resource definition and AI tool registration.
- `plugin-block-cross-join/src/server/__tests__/query-integration.test.ts`: real HTTP checks for authorized rows/fields and denied requests.
- **Official/base reference, read-only:** `@nocobase/plugin-workflow-aggregate` demonstrates server and v2 registration into separate workflow instruction registries. Do not update this package.

## Version/tooling pitfalls

The root `package.json` specifies `engines.node >= 22` while its `volta` field still names `20.16.0`; CI builds custom plugins on Node 22. Root TypeScript is 5.1.3. Check the active runtime and compiler diagnostics before changing configuration.
