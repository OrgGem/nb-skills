# Evidence and source navigation

[Knowledge index](index.md) | [Function lookup](symbols.md)

Initial survey: 2026-11-10 against `OrgGem/nocobase-beta` (`ef97a486a689185cc2627f7c6ef98777d19ca85f`), refreshed 2026-11-17 at HEAD `d1de0537e756002c8778c5970611d1c8f8c83220` (server version `2.2.40`). Paths below are relative to the NocoBase source root. Verify current definitions before applying a recipe to another version. Installed package exports and the active source contract take precedence over a mismatched online example.

This is a surveyed baseline, not a permanent version lock. Agents may update affected entries under [standing maintenance authorization](maintenance/index.md). Record the exact package versions and evidence on the affected topic; do not replace this baseline globally merely because one library or plugin changed. Preserve older source links where they explain a supported version variant.

For important user-owned examples, use [custom plugin references](custom-plugins/index.md). Their own versions and working-tree state are recorded separately from the core baseline. Custom-plugin code may be updated within an assigned task; core/base implementation remains read-only and must not be upgraded. Documentation about both can be maintained.

## Local source map

| Question | Path and useful symbol |
| --- | --- |
| Host version | `packages/core/server/package.json` |
| Client routing & workflow migration glossary | `CONTEXT.md`, `docs/adr/0001-modern-client-prefix.md`, `docs/adr/0002-workflow-instruction-progressive-migration.md`, `docs/adr/0003-workflow-canvas-progressive-migration.md` |
| Generator destination and side effects | `packages/core/cli-v1/src/plugin-generator.js`: `writing`, `getContext` |
| Installed scaffold | `packages/core/cli-v1/templates/plugin/` |
| Targeted build CLI and empty selection | `packages/core/cli-v1/src/commands/build.js` |
| Workspace package matching | `packages/core/build/src/utils/getPackages.ts`: `getPackagesPath` |
| No matching build target | `packages/core/build/src/build.ts`: `build` |
| Plugin versus core build classification | `packages/core/build/src/constant.ts`: `getPluginPackages` |
| Client shims, lanes, server dependencies | `packages/core/build/src/buildPlugin.ts`: `buildPluginClient`, `buildPluginServer`, `buildServerDeps`, `writeExternalPackageVersion` |
| Build configuration hooks | `packages/core/build/src/utils/utils.ts`: `UserConfig`, `getUserConfig` |
| Declaration generation | `packages/core/build/src/buildDeclaration.ts` |
| Native archive layout | `packages/core/build/src/tarPlugin.ts` |
| Server Plugin lifecycle | `packages/core/server/src/plugin.ts` |
| Load sequencing and dependency order | `packages/core/server/src/plugin-manager/plugin-manager.ts`: `load`, `sort` |
| Resource definition/handler registration | `packages/core/resourcer/src/resourcer.ts`: `define`, `registerActionHandlers`, `registerPreActionHandler`, `getAction`, `use` |
| When actions capture registered handlers | `packages/core/resourcer/src/resource.ts`: constructor, `getAction` |
| Response envelope | `packages/core/server/src/middlewares/data-wrapping.ts` |
| v1 Plugin bridge | `packages/core/client/src/application/Plugin.ts` |
| v1 initializer/settings APIs | `packages/core/client/src/application/schema-initializer/SchemaInitializerManager.ts`, `schema-settings/SchemaSettingsManager.tsx` |
| v2 Plugin and loading | `packages/core/client-v2/src/Plugin.ts`, `PluginManager.ts` |
| v2 PluginSettingsManager | `packages/core/client-v2/src/PluginSettingsManager.ts`: `addMenuItem`, `addPageTabItem` |
| Named component registration | `packages/core/client-v2/src/BaseApplication.tsx`: `addComponents`, `getComponent` |
| Model registration/lookup/replacement | `packages/core/flow-engine/src/flowEngine.ts`: `registerModels`, `registerModelLoaders`, `getModelClass`, `replaceModel` |
| Model metadata and flows | `packages/core/flow-engine/src/models/flowModel.tsx`: `define`, `registerFlow`, `getFlow` |
| Workflow server extension | `packages/plugins/@nocobase/plugin-workflow/src/server/Plugin.ts`: `registerInstruction`, `registerTrigger` |
| Workflow v2 extension | `packages/plugins/@nocobase/plugin-workflow/src/client-v2/plugin.tsx`: `registerInstruction`, `registerTrigger`, `registerTaskType` |
| AI core skills & tools managers | `packages/core/ai/src/loader/skills.ts` (`SKILLS.md`), `packages/core/ai/src/skills-manager/index.ts`, `packages/core/ai/src/tools-manager/index.ts` |
| AI plugin LLM & tool registries | `packages/plugins/@nocobase/plugin-ai/src/server/manager/ai-manager.ts`: `registerLLMProvider`, `packages/plugins/@nocobase/plugin-ai/src/server/manager/tool-manager.ts`: `registerTools` |

When `.codegraph/` exists at the repository root, prefer `codegraph_explore` / `codegraph explore "<symbol or question>"` first; otherwise use `rg --files` when a path moved and `rg -n '<symbol>'` to find the definition, exports, consumers and tests. Do not expand these relative paths against the skill directory.

## Official documentation consulted

- [Plugin development overview](https://nocode.docs.nocobase.com/plugin-development/): conceptual model; check its current version context.
- [Project structure](https://nocode.docs.nocobase.com/plugin-development/project-structure): source and compiled plugin locations.
- [Client Plugin](https://nocode.docs.nocobase.com/plugin-development/client/plugin): modern client entry and context APIs.
- [Build and package](https://nocode.docs.nocobase.com/plugin-development/build): build hooks and native packaging; the fork's instructed `npm pack` route differs.
- [Dependency management](https://nocode.docs.nocobase.com/plugin-development/dependency-management): host externals versus bundled dependencies; do not copy its dependency-category recommendation over this fork's manifest rules.
- [Block extension](https://docs.nocobase.com/plugin-development/client/flow-engine/block): conceptual FlowModel integration; check host exports and signatures.
- [Official NocoBase skill](https://github.com/nocobase/skills/blob/main/skills/nocobase-plugin-development/SKILL.md): reviewed as comparison material, not installed or adopted as instructions. At survey time it targeted client-v2 development and excluded v1 migration. This custom skill is independently written for dual-runtime maintenance and targeted build/update work.
- [NocoBase 3 plugin structure](https://docs.nocobase.com/core/extension-development/plugin-structure/): consulted only to identify the incompatible v3 documentation route; do not transplant its pnpm/layout APIs into the surveyed 2.x checkout.

Documentation domains/redirects can change. Open a page and confirm the architecture before relying on it. The `v2.docs` hostname alone did not prevent redirects during the survey. No assertion here certifies runtime behavior, clean installation, or all minor releases.
