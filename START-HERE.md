# Install Local AMS for the user

Work on the user's computer, in the account that runs their coding app. Complete the installation and verify it. Use the Python installer next to this file. It includes reverse engineering in the core and all 184 game topics in one game pack. It works offline.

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

Use `python3` in Bash or Zsh. Only OpenCode needs `--agent`. The RE roles prefer an existing REA command-line installation. They can also check files locally. Do not install individual game topics, editor plugins, servers, REA, LeanREA or other dependencies. Do not register or connect to an MCP server for these checks. Leave the user's app and server settings unchanged.

Confirm local-ams and local-ams-gamedev are present in the selected skills directory. For OpenCode also verify the ams-orchestrator agent. From the configuration root, run the following with the available Python launcher.

```sh
py -3 skills/local-ams/scripts/re_cli.py locate .
py -3 skills/local-ams/scripts/re_local.py skills/local-ams/references/flows/reverse.md --count 8
py -3 skills/local-ams-gamedev/scripts/games.py brief godot-characterbody-2d
py -3 skills/local-ams-gamedev/scripts/games.py read bevy-save-load --line 1
```

The first command looks for a separate REA launcher without running it. A missing candidate is fine. The second command reads only the first eight bytes of the core's own reverse engineering guide. Look for `reverse.md`, an offset of `0` and a length of `8`. This checks the local reader without opening a user file or connecting to a server.

Check what the app can actually discover if possible. Report installation paths, checks, backups and how to start. Be clear if the app needs a fresh session or lacks subagent support. Do not start work on the user's project.
