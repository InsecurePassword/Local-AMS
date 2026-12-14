# Local AMS user guide

[Installation and examples](README.md) · [Let your AI install Local AMS](START-HERE.md)

[Project workflows](#projects-with-several-deliverables) · [FFXIV Dalamud plugins](#ffxiv-dalamud-plugin-development) · [Reverse engineering](#reverse-engineering) · [Game development](#give-it-an-outcome)

## Other setups

For most apps, use the [installation table](README.md#install-it-yourself). The installer accepts a custom configuration folder. If your app looks for skills in `MyApp/skills`, give the installer the `MyApp` folder. It creates the two skill folders inside it. Only OpenCode uses the optional primary agent.

To share skills with compatible apps in just one project, open a terminal in the project folder and run the installer from its download location. Replace the example installer path with yours.

```powershell
py -3 "path/to/Install-Local-AMS-Integrated.py" --config-root ".agents" --upgrade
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
| `--upgrade` | Back up and replace matching components from 1.0.0, the Development build and earlier Integrated releases, including the reverse engineering update. Leave current components in place and refuse modified or unrecognized files. |
| `--check` | Verify the chosen installation without changing it. |
| `--dry-run` | Check destinations and conflicts without installing. |
| `--project "path/to/project"` | Install into an existing project's `.opencode` directory. |
| `--config-root "path/to/config"` | Choose a custom configuration root. |
| `--core-only` or `--game-only` | Update just one component. Use the matching pair for automatic task routing. |

If you need to roll back, stop active work, move just the newly installed components out of the skills directory and restore the previous components from `.local-ams-backups/prior-*` under the configuration root. Leave other skills and your project's `.local-ams` history in place.

## Projects with several deliverables

Describe the outcome, how you will know it works and any limits. Local AMS can track a larger project across multiple assignments. You can still ask for a quick fix without setting up a project plan.

> Use Local AMS to track this as one project. Add CSV export, update the help page and give me a sample file. Check that fields containing commas and accented characters survive a round trip. Keep the work local.

The coordinator records each requirement and gives one specialist at a time the work it can start. If the export works but the help page is missing, the project stays open. If the file format changes, the coordinator revisits the checks that depended on it. A fresh reviewer checks the final result against your original request.

### Research and setup

> Find out which PDF library fits this app's existing runtime. Compare the two options in our notes, test the most promising one with a small local sample and explain what remains uncertain. Leave project files unchanged.

Local AMS looks for tools already available and checks that they work. For an unfamiliar choice, it compares source material with the project and tests the important assumptions where possible. If setup needs additional access, the agent explains what it needs and continues independent work within your permissions.

### Websites and releases

> Build a local preview of our product site. Check navigation on mobile, keyboard access, links and technical SEO. Give me a release checklist and keep the site private.

The website workflow covers content, layout and the actions a visitor needs to complete. For search engine optimization (SEO), it can check page titles, canonical URLs, the sitemap and crawler instructions. The report distinguishes local checks from live results. A preview cannot establish that a search engine has indexed a page.

Request publication separately or include the exact destination in your goal. Local AMS checks permission before publishing and verifies the result at the destination when access allows. If a connection drops during an upload, the agent checks what arrived before retrying. Payments and domain registration stay with you.

### Pausing and resuming

Ask the coordinator to pause. When you're ready, reopen the same project and tell it to resume. It checks the previous worker's status, saved results and outstanding work before continuing. Automatic continuation depends on your app returning control to the coordinator. The installer starts no background service.

## FFXIV Dalamud plugin development

Open your plugin repository and mention **Dalamud** in your request. The core loads the plugin guidance only for relevant work. There is no extra skill to install or enable. The Godot and Bevy game pack is optional for plugin work.

> Use Local AMS to update this FFXIV Dalamud plugin after the patch. Keep the current release channel and preserve existing settings. Build and test offline. Tell me what still needs an in-game check.

The specialist checks the project's references, SDK and dependencies against the intended game build, platform and Dalamud version. If the target is unclear, it can still investigate the source and run isolated checks. It records what remains unknown. A successful build alone leaves in-game compatibility unverified.

You can also ask for a new plugin, a focused customization or a catalog comparison.

> Compare these two plugin catalogs. Show which entries changed channels or versions. Leave my installed plugins and feeds alone.

Catalog listings, installed versions and results from a tested build are tracked separately. Reviewing a catalog never installs or enables its entries. The Local AMS installer leaves FFXIV, Dalamud and your plugins untouched. Using the game, changing release channels or submitting a plugin requires separate permission and a check of the relevant rules.

## Reverse engineering

Use the core skill, `local-ams`, to document a format, preserve old data or make software work together. Tell it which files you have permission to inspect, what you already know and what it may change. If you have a saved analysis project, identify the version that contains your notes.

> Use Local AMS to document the level number in these two saves from my game. One is from level 3 and one is from level 4. Compare the files without changing them or running the game. Tell me what another sample could confirm.

Local AMS assigns one worker at a time. You can ask in plain language and let it choose each role.

1. **A41 investigates.** It records where it found each clue and separates observations from guesses. For example, several values might change between saves. A change from 3 to 4 alone cannot establish which value tracks the level.
2. **A42 checks the findings independently.** Once A41 submits its findings, Local AMS automatically gives a fresh reviewer a reference to the saved findings and checks that they stay unchanged during review. A42 checks the original evidence without editing it and reports which claims hold up, which fail and which remain uncertain.
3. **A19 verifies the result.** After any requested corrections and rechecks, a fresh verifier compares the whole result with your original goal. A completed review can still uncover errors.

For an **audit only**, provide the existing claims and their original evidence. Local AMS starts with A42 and skips repairs. A19 checks whether the report covers your request, even when the report finds mistakes.

> Use Local AMS to audit only the attached description of our save format against these sample saves. List any unsupported claims and show the evidence. Leave the description and saves unchanged.

### Using REA without an MCP server

Only the two RE roles look for [REA by morluto](https://github.com/morluto/rea). If the [REA CLI](https://github.com/morluto/rea/blob/main/docs/getting-started/cli.md) is installed, the worker runs it directly. It looks up relevant commands in small groups, keeps large reports in authorized files and passes the next worker only the details it needs. This also lets a worker discover new commands as you update REA.

If you already use REA, make its trusted `rea` or `rea-agents` launcher available on your app’s PATH. For a portable copy, you can give the agent the path to the launcher or set `LOCAL_AMS_REA` to its absolute path before starting your app. Keep the launcher outside the project being inspected. To add REA separately, see its [installation guide](https://github.com/morluto/rea/blob/main/docs/getting-started/installation.md). The Local AMS installer leaves your existing tools alone.

Commands run in separate processes. Some operations need additional analysis software, a saved project or an ongoing session. Local AMS checks what the installed tools actually support. It keeps any unsupported claim open and tells you what evidence is missing.

### When REA is unavailable

Workers can use the built-in file reader and other permitted local tools. [LeanREA by aicodeking](https://github.com/aicodeking/leanrea) inspired this approach.

The reader checks a small part of a file without running it. A sample can show the bytes at one location. It cannot establish the layout of every save or recover notes held only in a saved analysis project. If a check needs an unavailable project or tool, or lacks permission, Local AMS reports what it could not verify. It will not use local tools to get around a restriction.

Keep originals intact and use a working copy for any authorized edits. Running a program, loading its code, attaching to a running process or contacting a live service requires explicit permission. This workflow excludes bypassing protections, recovering secrets, finding vulnerabilities and building exploits.

### Optional REA MCP

Local AMS does not register an MCP server. It uses [REA MCP by morluto](https://github.com/morluto/rea) only if you explicitly ask for it and your app already makes it available. Neither REA nor LeanREA is required. If a check specifically requires REA, local file samples cannot replace it.

Some apps include descriptions of every enabled tool in the model's context, even when a task never uses those tools. If you already have REA MCP enabled and want to keep those descriptions out of your conversations, disable that server in your app's MCP settings and start a fresh session. Local AMS leaves those settings alone.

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
