# plugin-custom-llm: Custom OpenAI/Gemini-compatible LLM & embedding provider

[Custom plugin catalog](index.md) | [Knowledge index](../index.md)

**Custom reference plugin — updates/fixes allowed within the assigned task. NocoBase core/base implementation remains read-only; do not modify or upgrade it.**

## Purpose

Registers a configurable custom LLM and embedding provider (`custom-llm`) into `@nocobase/plugin-ai` with request/response mapping, streaming normalization and NocoBase 2.2.x provider compatibility (written against 2.2.40; host is 2.2.52 as of 2026-11-29, re-verify provider contracts).

## Survey scope

- Checked: 2026-11-29; OrgGem/nocobase-beta, HEAD `80fa4ca378` (symbols and tests re-verified; earlier survey 2026-11-17 at `d1de0537e756`).
- Custom package version: `1.4.24`; host baseline: 2.2.52 (rechecked 2026-11-29). Recheck independently on use.
- Source root: `packages/plugins/plugin-custom-llm/`.
- v1 and v2 source entry files are present.
- Evidence level: manifest/source-navigation inspection.

## Main functions and entry points

| Symbol | Purpose | Source |
| --- | --- | --- |
| `PluginCustomLLMServer.load` | Registers `custom-llm` provider options on `app.pm.get('ai').aiManager`. | `src/server/plugin.ts:12` |
| `CustomLLMProvider` | Implements LangChain/NocoBase `LLMProvider` chat model creation, tool-call/thought normalization and custom fetch mapping. | `src/server/llm-providers/custom-llm.ts:847` |
| `ProviderSettingsForm` | Renders modern-client (`client-v2`) provider configuration fields. | `src/client-v2/settings.tsx:77` |

Declared plugin peers: `@nocobase/plugin-ai`, `@nocobase/plugin-file-manager`.

## Test starting point

`packages/plugins/plugin-custom-llm/src/server/__tests__/provider-compatibility.test.ts` and `src/server/__tests__/stream-robustness.test.ts`.

## Adaptation and review notes

Inspect `@nocobase/plugin-ai` `LLMProvider` / `EmbeddingProvider` base contracts in the active NocoBase release before changing streaming chunks, tool-call IDs or reasoning suffixes. Register matching client forms in both supported runtimes when adding provider fields.

## Related guidance

- [AI providers, tools, and skill systems](../base-plugins/ai-and-skills.md)
- [Extend/override](../development/extension-override.md)
- [Test/review/fix](../validation/test-review-fix.md)
