# OrgGem NocoBase Agent Skills (`nb-skills`)

Shared agent skills repository for NocoBase 2.x custom plugin development across Antigravity, Claude Code, and Codex workspaces.

## Included Skills

| Skill | Path | Purpose |
| --- | --- | --- |
| `nocobase-custom-plugin` | `skills/nocobase-custom-plugin/` | Create, update, debug, test, review, build, and pack custom NocoBase 2.x plugins (client v1/v2 + server), including lifecycle/HA leak checks (`scripts/inspect_plugin.py`). |

## Use as a Standalone Sub-Repo in Any Project

Keeping this repository mounted at `.agents/nb-skills` lets multiple projects share and sync skills via git without modifying the parent repository's tracked files or `.gitmodules` (especially when `.agents/` is excluded by the parent repo's fork policy).

### Windows (PowerShell)

```powershell
# 1. Clone as a standalone sub-repo inside the target workspace
git clone https://github.com/OrgGem/nb-skills.git .agents/nb-skills

# 2. Link all skills into .agents/skills/* and .claude/skills/* via directory junctions
.\.agents\nb-skills\scripts\link-skills.ps1
```

### macOS / Linux (Bash)

```bash
# 1. Clone as a standalone sub-repo inside the target workspace
git clone https://github.com/OrgGem/nb-skills.git .agents/nb-skills

# 2. Symlink all skills into .agents/skills/* and .claude/skills/*
bash .agents/nb-skills/scripts/link-skills.sh
```

## Syncing Updates

```bash
# Pull latest shared skills
git -C .agents/nb-skills pull --ff-only

# Push skill improvements from any workspace
git -C .agents/nb-skills status
git -C .agents/nb-skills add -A
git -C .agents/nb-skills commit -m "docs(nocobase-custom-plugin): ..."
git -C .agents/nb-skills push origin main
```

## Verify Skill Helpers

```bash
python -B -m unittest discover -s .agents/nb-skills/skills/nocobase-custom-plugin/scripts/tests -v
```
