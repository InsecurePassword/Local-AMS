# Local AMS · Integrated game specialists

[Installation and examples](README.md) · [Let your AI install Local AMS](START-HERE.md)

## Other setups

For most apps, use the [installation table](README.md#install-it-yourself). The installer accepts a custom configuration folder. If your app looks for skills in `MyApp/skills`, give the installer the `MyApp` folder. It creates the two skill folders inside it. Only OpenCode uses the optional primary agent.

For example, to share skills with compatible apps in just one project, replace the sample path with your project's path.

```powershell
py -3 Install-Local-AMS-Integrated.py --config-root "C:/Projects/MyGame/.agents" --upgrade
```

In a fresh session ask the agent to list the available Local AMS skills. Look for `local-ams` and `local-ams-gamedev`. If one is missing, check the active project, skills settings and whether a project copy is taking priority. If your app can load skills but cannot start workers, ask for `local-ams-gamedev` directly. A model chat window without file or command access cannot run the coordinator.

For help with each app's settings, see the official guides for [OpenCode](https://opencode.ai/docs/skills/), [Claude Code](https://code.claude.com/docs/en/skills), [Codex](https://developers.openai.com/codex/skills/), [Gemini CLI](https://geminicli.com/docs/cli/skills/), [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/), [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md), [Cursor](https://cursor.com/docs/context/skills), [Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Cline](https://docs.cline.bot/features/skills) and [Kilo Code](https://kilo.ai/docs/customize/skills).

## Install or upgrade OpenCode

Save the Python installer in a convenient folder. Let any active Local AMS run finish or pause safely before replacing its files. Open PowerShell in the download folder and run the following with Python 3.10 or later and SQLite support.

```powershell
py -3 .\Install-Local-AMS-Integrated.py --agent --upgrade
py -3 .\Install-Local-AMS-Integrated.py --agent --check
```

The first command also handles a fresh install. Use `python` if you do not have the Windows Python launcher. Open the project in OpenCode and select **ams-orchestrator**. The installer leaves your default agent, model, MCP configuration, other skills and project files alone. The installer and all included specialist material work offline.

If you installed the previous version with a project or custom location, repeat that option on both commands. Otherwise the location is your account's `~/.config/opencode` directory.

| Option | Purpose |
| --- | --- |
| `--agent` | Include the selectable OpenCode primary. Omit for an existing primary that can delegate. |
| `--upgrade` | Back up and replace matching components from the original 1.0.0 or previous Development build. Refuse modified or unrecognized files. |
| `--check` | Verify the chosen installation without changing it. |
| `--dry-run` | Check destinations and conflicts without installing. |
| `--project "G:\Games\My Project"` | Install into this existing project's .opencode directory. |
| `--config-root "G:\Tools\OpenCode"` | Choose a custom configuration root. |
| `--core-only` or `--game-only` | Update just one component. Use the matching pair for automatic task routing. |

If you need to roll back, stop active work, move just the newly installed components out of the skills directory and restore the previous components from `.local-ams-backups/prior-*` under the configuration root. Leave other skills and your project's `.local-ams` history in place.

## Give it an outcome

> Use Local AMS. Fix the extra jumps that happen when I tap jump just before landing on a moving platform. Preserve the game's current feel and engine version. Reproduce the issue and verify the fix.

The coordinator identifies the game root and active workflow through a worker. For a Godot 2D controller, a controls worker can receive `godot-characterbody-2d`, check how a buffered input is consumed, and compare landings at different frame rates. If the problem moves to action mapping, that worker can consult input handling at that point. You do not need to specify a specialist, genre, version flag or install command for each change.

Local AMS continues to use one worker at a time. A specialist combines that worker's assignment and authority with a focused method, a check and access to the full original source for that topic. The ordinary native skill discovery path remains available for new tools and other domains.

## What reaches the model

| Stage | Information available |
| --- | --- |
| OpenCode discovery | The Local AMS core and one game pack. No individual GDAS registrations. |
| Assignment | One automatically selected internal ID when there is a match, plus an optional bound genre hint. Explicit topic requests take priority. |
| Worker | A compact procedure and verification scenario. The worker checks relevance, can narrow ambiguous matches and can use a different specialist as the task changes. |
| Deeper reference | A selected file excerpt, limited to 40 lines and about 3,000 characters of source per read. File listings are paged. |

The selector uses the bound engine, worker role, task words and phrases. A tie leaves the choice to the worker. The worker can use existing project guidance, look up another topic or skip an irrelevant suggestion. The 184 topics do not create 184 agents. Existing host skills, MCP tool descriptions and user-installed copies of GDAS remain under the host's control. Local AMS does not remove them.

## Godot and Bevy versions

Use the editor and build selected by the project. A Godot feature tag describes the project. Verify the running editor separately. For Bevy, use the dependency actually resolved for the active workspace member and its enabled features. A single lockfile may describe several versions.

The bundled source snapshot targets Godot 4.7+ and Bevy 0.20+. The new procedures do not enforce either baseline. Workers check version-sensitive examples against the actual editor, local documentation or a focused build. Upgrading the engine is a separate requested job. Older or newer targets may need different API calls and may lack a compatible editor bridge.

## Editor tools

Honor the project's existing owner. Otherwise prefer [GDHarness](https://github.com/Aureliolo/gdharness) when available. [Godot AI](https://github.com/hi-godot/godot-ai) can cover a gap or serve as the chosen bridge. Neither is installed or reconfigured by Local AMS.

- **GDHarness** — Follow the installed contract. Confirm connection, freshness, project identity and engine build. Use narrow class lookups, runtime observations and editor output after a run. Reuse the existing editor. See the [agent guide](https://github.com/Aureliolo/gdharness/blob/b6c429c590e6654fca96c0035f7aa507cde0110c/docs/agent.md).
- **Godot AI** — Identify the correct editor session, keep the session pinned and protect pending editor changes from autosave. Use the smallest relevant API query and check editor and game logs. See its [tool reference](https://github.com/hi-godot/godot-ai/blob/711622f67ebf01a606f199987f270d8c777bf0c9/docs/TOOLS.md).
- **Both available** — One owner edits or runs the project at a time. Verify state before changing owners. If neither bridge is suitable, use existing project checks and identify any missing live evidence.

A development bridge can expose its own tools or helper skill. Local AMS cannot suppress that metadata. The full GDAS suite requires no separate plugin installation.

## Optional checks

The following PowerShell examples assume a global installation. They are useful for inspecting a route or debugging a worker report. They are unnecessary for normal playtesting and development.

```powershell
$skills = Join-Path $HOME ".config\opencode\skills"
$games = Join-Path $skills "local-ams-gamedev\scripts\games.py"
$core = Join-Path $skills "local-ams\scripts\ams.py"
py -3 $games route godot --query "jump buffer"
py -3 $games brief godot-characterbody-2d --root .
py -3 $games read godot-characterbody-2d --find "floor"
py -3 $games brief bevy-save-load
py -3 $core status
py -3 $core history --limit 3
```

## About the game pack

[Game Dev Agentic Skills by Divergent AI](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) supplies 100 Godot topics, 83 Bevy topics and a shared reader. All the original guides, references and scripts are included offline under [LGPL v3](licenses/LGPL-3.md). You can read a topic without running any of its example scripts.

The installer has been tested in temporary Linux folders and the game workflow has been exercised in headless Godot. The other app setups use their documented skills folders. Actual delegation and editor connections depend on your installed app and permissions.
