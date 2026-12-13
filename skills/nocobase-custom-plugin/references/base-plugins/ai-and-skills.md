# AI providers, tools, and skill systems

[Knowledge index](../index.md) | [Category index](index.md)

Search terms: AI, LLM, provider, embedding, toolsManager, registerTools, registerLLMProvider, SKILLS.md, SKILL.md, Skill Hub, Skill Registry, AI Employee

Coverage: source-oriented overview of `@nocobase/ai`, `@nocobase/plugin-ai`, and the OrgGem custom Skill Hub / Skill Registry ecosystem, checked 2026-11-17 against NocoBase 2.2.40 / OrgGem HEAD `d1de0537e756`.

## Overview: two distinct skill systems in this repository

Do not conflate upstream NocoBase AI employee skills with custom Skill Hub / Skill Registry packages:

| Aspect | Core `@nocobase/ai` / `@nocobase/plugin-ai` | Custom Skill Hub (`plugin-agent-orchestrator`) & `plugin-skill-registry` |
| --- | --- | --- |
| Markdown filename | **`SKILLS.md`** (plural, scanned by `SkillsLoader`) | **`SKILL.md`** (singular, read from skill package root) |
| Frontmatter parser | `gray-matter` (`packages/core/ai/src/loader/skills.ts:17`) | Custom markdown frontmatter parsers (`json-fields.ts`, `skill-markdown-meta.ts`) — prefer single-line scalar values unless parser supports block scalars |
| Persistence | `ai_skills` collection via `skillsManager.registerSkills` | `skillDefinitions` (runtime projection with immutable `toolName`) + `skillRegistryPackages` / `skillRegistryVersions` (immutable catalog) |
| Execution model | Prompt instructions + TypeScript tools under `tools/**/*.ts` | Sandboxed Python/Node scripts executed by `SandboxRunner` after `CodeValidator` + import-whitelist checks, exposed to AI via dynamic tool `skill_hub_<slug>` |

## Main upstream extension points (read-only core/base)

| Function | Purpose / input-output notes | Detailed source |
| --- | --- | --- |
| `ServerAIManager.registerLLMProvider` | Provider key and `LLMProviderMeta` -> registers custom server LLM/embedding adapter on `app.pm.get('ai').aiManager`. | `packages/plugins/@nocobase/plugin-ai/src/server/manager/ai-manager.ts:67` |
| `ClientAIManager.registerLLMProvider` | Provider key and `LLMProviderOptions` -> registers provider & model forms in modern client (`client-v2`). | `packages/plugins/@nocobase/plugin-ai/src/client-v2/manager/ai-manager.ts:70` |
| `ServerToolsManager.registerTools` | `ToolRegisterOptions` (or array) -> registers callable AI Employee tools on `aiPlugin.aiManager.toolsManager` or core `toolsManager`. | `packages/plugins/@nocobase/plugin-ai/src/server/manager/tool-manager.ts:88` |
| `DefaultToolsManager.registerTools` | Core tool registration (`@nocobase/ai`). | `packages/core/ai/src/tools-manager/index.ts:61` |
| `DefaultSkillsManager.registerSkills` | Registers prompt/tool bundle into memory or `ai_skills` table. | `packages/core/ai/src/skills-manager/index.ts:57` |

## Custom Skill Hub & Skill Registry conventions (editable custom plugins)

- **Target plugin dependency:** `plugin-skill-hub` was merged into `plugin-agent-orchestrator` (`SkillHubSubFeature` on `orchestratorPlugin.skillHub`). Custom skill plugins must declare `"plugin-agent-orchestrator"` in `peerDependencies` and resolve `this.app.pm.get('plugin-agent-orchestrator')?.skillHub` (never rely solely on legacy `plugin-skill-hub`).
- **Template discovery & `toolName`:** Skill plugins expose `getSkillTemplates()` on their server `Plugin` class and optionally push via `skillHub.registerSkillTemplate(this.name, template)`. Direct `skillDefinitions` repository creates must populate `toolName: buildSkillToolName(name)` (HTTP `resourceManager` middleware only populates `toolName` for REST requests) and avoid overwriting admin `enabled` toggles on restart.
- **Instruction alignment:** `SkillHubSubFeature.getSkillDescriptionForAI` injects up to 24,000 chars of `SKILL.md` into the AI Employee's tool description. Ensure `SKILL.md` describes how to call the sandboxed tool's `inputSchema` rather than instructing the AI to run local bash/CLI scripts.
- **Sandbox validation:** Any generated or bundled skill code must pass `CodeValidator.validate` + `validateImports` (`packages/plugins/plugin-agent-orchestrator/src/server/services/CodeValidator.ts`) against `PYTHON_BUILTINS` / `NODE_BUILTINS` plus allowed `packages`.
- **Registry export grants:** `plugin-skill-registry` never self-grants read access; provider records must explicitly opt in via `skillDefinitions.registryExportEnabled = true` or `gitRepositories.registryExportEnabled = true`.

## Local source

- `packages/core/ai/src/loader/skills.ts`
- `packages/plugins/@nocobase/plugin-ai/src/server/manager/ai-manager.ts`
- `packages/plugins/plugin-custom-llm/` ([card](../custom-plugins/plugin-custom-llm.md))
- `packages/plugins/plugin-agent-orchestrator/src/server/skill-hub/plugin.ts` ([card](../custom-plugins/plugin-agent-orchestrator.md))
- `packages/plugins/plugin-skill-registry/` ([card](../custom-plugins/plugin-skill-registry.md))

## Related topics

- [Lifecycle and dependency order](../core/architecture.md)
- [Authentication and ACL](../core/security.md)
- [Custom plugin catalog](../custom-plugins/index.md)
