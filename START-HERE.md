# Install or update Local AMS 1.0

## Scope of this installation

Install the bundled core and game pack for the requested app, unless the user selected just one. The core already includes work tracking, project hygiene, rebuild blueprints, reverse engineering and Dalamud guidance. The game pack contains all 184 topics. No separate activation or per-topic installation is needed.

**During installation and its checks only**, use the offline installer and bundled samples. Leave games, launchers, plugins, external tools and MCP servers alone. No REA, LeanREA, FFXIV, Dalamud or engine installation is required. Do not start project work, run cleanup, compress or restore files, or change app settings, global temporary folders or existing project records.

**For later project work**, follow the user's request, project rules and available permissions. Installing Local AMS neither grants nor revokes permission to use external tools. See the [guide](Local-AMS-Integrated-Guide.md) for optional integrations.

## Choose the destination

1. Work in the account that runs the app. Confirm Python 3.10+ with SQLite. Wait for AMS jobs and their tools to finish before upgrading. Leave user applications running.
2. Identify the active skills directory, including project overrides. Reuse it and avoid duplicate installations. If conflicting copies are active, resolve the destination before writing. Never install across unrelated projects.
3. Open a terminal in the extracted folder. Use the matching command below. In Bash or Zsh replace `py -3` with `python3`. A custom `--config-root` takes the directory **containing** `skills`. For an OpenCode project install use `--project "path/to/project"` instead of --config-root. Use dedicated physical folders, never a drive root.

| Destination | PowerShell command |
| --- | --- |
| OpenCode with optional primary agent | `py -3 Install-Local-AMS-Integrated.py --agent --upgrade` |
| Apps configured for shared Agent Skills, including Codex | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.agents" --upgrade` |
| Claude Code | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.claude" --upgrade` |
| Cline | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.cline" --upgrade` |

Use `--agent` only to add or verify OpenCode's optional `ams-orchestrator` primary. Omit it for an existing delegating primary or a game pack without the core. For a single component append `--core-only` or `--game-only` throughout.

## Install and verify

1. Preview the chosen command with `--dry-run` added. Verify every destination. Stop on conflicts and preserve custom files and backups.
2. Run the previewed command without `--dry-run`. Replace `--upgrade` with `--check` and run again. Require `Verified.` for the selected files and optional primary.
3. In the reported installation path, find the folder containing `skills` and change into it. For default OpenCode use `$HOME/.config/opencode`. Run only the checks for installed components.

**Core**

```powershell
py -3 skills/local-ams/scripts/ams.py validate
py -3 skills/local-ams/scripts/re_local.py skills/local-ams/references/flows/reverse.md --count 8
```

Expect `valid` to be true and the bundled file sample to report `reverse.md`, offset 0 and length 8. Neither check uses external software or user files.

**Game pack**

```powershell
py -3 skills/local-ams-gamedev/scripts/games.py brief godot-characterbody-2d
py -3 skills/local-ams-gamedev/scripts/games.py read bevy-save-load --line 1
```

Expect a Godot brief and a Bevy excerpt. No editor needs to run.

Check app discovery if available. Report installed paths, checks, backups and [how to start](README.md#install-it-yourself). Distinguish verified files from discovery and actual delegation. Mention any need for a fresh session or missing subagent support.
