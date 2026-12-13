# OrgGem NocoBase Agent Skills (`nb-skills`)

Shared agent skills repository for NocoBase 2.x custom plugin development, review, testing, and operations across **Antigravity**, **Claude Code**, and **Codex** workspaces.

## Why a Standalone Sub-Repo?

In forked repositories such as `OrgGem/nocobase-beta`, `.agents/` and `.claude/` are excluded by the parent repository's gitignore and commit-scope guardrails (`[fork-scope]`). Mounting `nb-skills` as a standalone nested git repository at `.agents/nb-skills` provides:

- **Single source of truth** across Antigravity (`.agents/skills/*`) and Claude Code (`.claude/skills/*`) via directory junctions / symlinks.
- **Zero contamination** of the parent repository's tracked working tree or `.gitmodules`.
- **Instant multi-project sharing** — pull updates in one command across every NocoBase workspace.

## Repository Layout

```text
nb-skills/
├── README.md
├── LICENSE
├── .gitignore
├── scripts/
│   ├── link-skills.ps1              # Windows PowerShell junction linker (no Admin needed)
│   └── link-skills.sh               # macOS / Linux symlink linker
└── skills/
    └── nocobase-custom-plugin/
        ├── SKILL.md                 # Compact skill router
        ├── references/              # Progressive-retrieval references (core, client v1/v2, workflows, validation, OrgGem profile)
        └── scripts/
            ├── inspect_plugin.py    # Static structure, archive, and server lifecycle checker
            └── tests/
                └── test_inspect_plugin.py
```

## Included Skills

| Skill | Path | Coverage |
| --- | --- | --- |
| **`nocobase-custom-plugin`** | `skills/nocobase-custom-plugin/` | End-to-end NocoBase 2.x custom plugin development (client v1 + v2, server resources/ACL/migrations, workflow-backed pipelines, restart/reload lifecycle hardening, Windows PowerShell build & `npm pack` workflow, and static checks via `inspect_plugin.py`). |

### Key Guardrails Built into `nocobase-custom-plugin`

- **Server restart/reload cleanup:** Core `PluginManager` never invokes `plugin.beforeStop()`, `plugin.beforeUnload()`, or `plugin.beforeDestroy()`. Timers, pools, and `cronJobManager` jobs must be torn down on both `beforeStop` and `beforeReload` events (and mirrored in `beforeDisable`/`afterDisable`/`beforeRemove`).
- **`prependListener('beforeStop', fn)` leak prevention:** Tag callbacks with `_reinitializable = true` before calling `prependListener` so `app.reInitEvents()` removes them across reloads instead of triggering `MaxListenersExceededWarning`.
- **Proxy vs raw `Application` state:** Store per-app runtime state on `Symbol.for('<plugin>.<state>')` instead of `WeakMap<Application, State>` (since `this.app` is a `Proxy` while `ctx.app` is the raw `Application`).
- **Restart catch-up & outbound timeouts:** Schedule short startup catch-up (3–15 s) for reconcilers/pollers and pass `AbortSignal` timeouts on all outbound `fetch()` calls under HA locks.
- **Dual-runtime client v1/v2 parity:** Preserve the active runtime prefix (`/admin/...` vs `/v/admin/...`) on redirects and keep v2 free of `@nocobase/client` imports.

## Quick Setup in Any Workspace

### Windows (PowerShell)

```powershell
# 1. Clone nb-skills into the target project under .agents/nb-skills
git clone https://github.com/OrgGem/nb-skills.git .agents/nb-skills

# 2. Link every skill under skills/* into .agents/skills/* and .claude/skills/*
.\.agents\nb-skills\scripts\link-skills.ps1
```

Optional flags for `link-skills.ps1`:

```powershell
# Link into a custom project root
.\.agents\nb-skills\scripts\link-skills.ps1 -ProjectRoot "D:\Git\my-nocobase-app"

# Skip linking into .claude/skills
.\.agents\nb-skills\scripts\link-skills.ps1 -IncludeClaude:$false
```

### macOS / Linux (Bash)

```bash
# 1. Clone nb-skills into the target project under .agents/nb-skills
git clone https://github.com/OrgGem/nb-skills.git .agents/nb-skills

# 2. Symlink every skill under skills/* into .agents/skills/* (and .claude/skills/* if present)
bash .agents/nb-skills/scripts/link-skills.sh
```

> **Note:** Re-run the link script whenever a **new** skill directory is added to `skills/`. Edits to files inside already-linked skills take effect immediately with `git pull`.

## Daily Sync Workflow

### Pull latest shared skills

```bash
git -C .agents/nb-skills pull --ff-only
```

If new skills were added upstream, re-run the linker script (`link-skills.ps1` or `link-skills.sh`).

### Commit and push skill improvements

Because `.agents/skills/<name>` and `.claude/skills/<name>` point directly into `.agents/nb-skills/skills/<name>`, edits made through either path are immediately visible in the sub-repo:

```bash
git -C .agents/nb-skills status
git -C .agents/nb-skills add -A
git -C .agents/nb-skills commit -m "docs(nocobase-custom-plugin): describe verified update"
git -C .agents/nb-skills push origin main
```

## Adding a New Shared Skill

1. Create `skills/<skill-name>/SKILL.md` with YAML frontmatter (`name` and `description`) plus optional `references/` and `scripts/`.
2. Document the new skill in the **Included Skills** table in this `README.md`.
3. Run helper tests (if any) and re-run `link-skills.ps1` / `link-skills.sh` to verify local discovery.
4. Commit and push inside `.agents/nb-skills`.

## Verification Commands

### Run `inspect_plugin.py` unit tests

```bash
python -B -m unittest discover -s .agents/nb-skills/skills/nocobase-custom-plugin/scripts/tests -v
```

### Inspect a NocoBase custom plugin (source, dist, or `.tgz` archive)

```bash
# Source & server lifecycle static checks
python -B .agents/skills/nocobase-custom-plugin/scripts/inspect_plugin.py --plugin packages/plugins/plugin-example

# Include built dist/ artifacts and packed .tgz archive verification
python -B .agents/skills/nocobase-custom-plugin/scripts/inspect_plugin.py \
  --plugin packages/plugins/plugin-example \
  --artifacts \
  --archive packages/plugins/plugin-example/plugin-example-1.0.0.tgz
```

## Troubleshooting

- **Parent repo shows `.agents/nb-skills` as untracked:** Add `.agents/` to your local `.git/info/exclude` (do not modify upstream `.gitignore` in protected forks).
- **Windows `mklink /J` fails:** Directory junctions do not require Administrator privileges, but the target filesystem must be NTFS and the link path must not be locked by another process.
- **Changes made in `.claude/skills/...` don't show up in `git -C .agents/nb-skills status`:** Verify `.claude/skills/<name>` is a junction/symlink (not a stale copied directory) by re-running `link-skills.ps1` / `link-skills.sh`.

## License

See [LICENSE](./LICENSE).
