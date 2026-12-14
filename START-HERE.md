# Install Local AMS 1.0 for the user

Work on the user's computer, in the account that runs their coding app. Complete the installation and verify it. Use the offline Python installer next to this file. The core includes project workflows, Dalamud plugin development and reverse engineering. The game pack includes all 184 game topics. Project hygiene, work history, rebuild blueprints and focused engineering methods are built into the core. There is no separate activation or registration step. Preserve existing project records, working files, quarantine and archives on upgrade. Never register a second cleanup process or install an extra collection for these features.

1. Identify the requested app and its active configuration. Look for existing Local AMS installations and project overrides. Prefer the existing location. Avoid duplicate copies when several apps share a skills folder. Never install in every project. If you cannot tell which of two conflicting installations is active, explain the choice to the user.
2. Check that Python 3.10 or newer is available with SQLite. Use the correct launcher for this computer. Let active Local AMS jobs finish before replacing their files.
3. Choose the matching command below. Use the actual home folder of the user running the app. For custom locations, pass the directory containing the skills folder. For an existing OpenCode project installation, use --project with the project root.
4. Run the chosen command with --dry-run added. Check the destinations. If the preview succeeds, run the command normally. Then replace --upgrade with --check and verify the result. Preserve the user's other settings, agents, skills, projects and backups. Stop on an installation conflict without overwriting custom files.

| App | Command in PowerShell |
| --- | --- |
| OpenCode | `py -3 Install-Local-AMS-Integrated.py --agent --upgrade` |
| Shared Agent Skills apps including Codex, Gemini CLI, Qwen Code, Pi and Cursor | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.agents" --upgrade` |
| Claude Code | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.claude" --upgrade` |
| Cline | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.cline" --upgrade` |

Use `python3` in Bash or Zsh. Only OpenCode needs `--agent`. The RE roles prefer an existing REA command-line installation. They can also check files locally. Do not install individual game topics, plugins, servers, REA, LeanREA, FFXIV, Dalamud or other dependencies. Do not launch or change any game or launcher. Do not register or connect to an MCP server for these checks. Leave the user's app and server settings unchanged.

Confirm local-ams and local-ams-gamedev are present in the selected skills directory. For OpenCode also verify the ams-orchestrator agent. From the configuration root, run the following with the available Python launcher.

```sh
py -3 skills/local-ams/scripts/ams.py validate
py -3 skills/local-ams/scripts/re_cli.py locate .
py -3 skills/local-ams/scripts/re_local.py skills/local-ams/references/flows/reverse.md --count 8
py -3 skills/local-ams-gamedev/scripts/games.py brief godot-characterbody-2d
py -3 skills/local-ams-gamedev/scripts/games.py read bevy-save-load --line 1
```

Check that `validate` succeeds and that `skills/local-ams/references/dalamud/entry.md` exists. The `locate` command looks for a separate REA launcher without running it. A missing candidate is fine. The reader check uses only the first eight bytes of the core's own reverse engineering guide. Look for `reverse.md`, an offset of `0` and a length of `8`. These checks need no user files or live services.

Confirm the core contains scripts/workspace.py, scripts/tracking.py, scripts/project_hygiene.py and scripts/rebuild.py. Never use a drive root as a project or configuration directory. Leave user and system temporary folder settings alone. Do not run any cleanup, compression or restoration during installation.

Check what the app can actually discover if possible. Report installation paths, checks, backups and how to start. Be clear if the app needs a fresh session or lacks subagent support. Do not start work on the user's project.
