# Local AMS 1.0 user guide

[Installation and examples](README.md) · [Let your AI install Local AMS](START-HERE.md)

[Work folders](#where-work-files-go) · [History and rebuilding](#history-and-rebuilding) · [Project workflows](#projects-with-several-deliverables) · [FFXIV Dalamud plugins](#ffxiv-dalamud-plugin-development) · [Reverse engineering](#reverse-engineering) · [Game development](#give-it-an-outcome)

## Other setups

For most apps, use the [installation table](README.md#install-it-yourself). The installer accepts a custom configuration folder. If your app looks for skills in `MyApp/skills`, give the installer the `MyApp` folder. It creates the two skill folders inside it. Only OpenCode uses the optional primary agent. For a core-only or game-only install, select the same component on every check and upgrade.

To share skills with compatible apps in just one project, open a terminal in the project folder and run the installer from its download location. Replace the example installer path with yours.

```powershell
py -3 "path/to/Install-Local-AMS-Integrated.py" --config-root ".agents" --upgrade
```

In a fresh session ask the agent to list the available Local AMS skills. Look for `local-ams` and `local-ams-gamedev`. If one is missing, check the active project, skills settings and whether a project copy is taking priority. If your app can load skills and run local commands but cannot start workers, ask for `local-ams-gamedev` directly. A model chat window without file or command access cannot run the coordinator.

For help with each app's settings, see the official guides for [OpenCode](https://opencode.ai/docs/skills/), [Claude Code](https://code.claude.com/docs/en/skills), [Codex](https://developers.openai.com/codex/skills/), [Gemini CLI](https://geminicli.com/docs/cli/skills/), [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/), [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md), [Cursor](https://cursor.com/docs/context/skills), [Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills), [Cline](https://docs.cline.bot/features/skills) and [Kilo Code](https://kilo.ai/docs/customize/skills).

## Install or upgrade OpenCode

Save the Python installer in a convenient folder. Wait for all Local AMS workers and their tools to stop before replacing files. Pausing the coordinator alone may leave a worker running. Open PowerShell in the download folder and run the following with Python 3.10 or later and SQLite support.

```powershell
py -3 .\Install-Local-AMS-Integrated.py --agent --upgrade
py -3 .\Install-Local-AMS-Integrated.py --agent --check
```

The first command also handles a fresh install. Use `python` if you do not have the Windows Python launcher. Open the project in OpenCode and select **ams-orchestrator**. The installer leaves your default agent, model, MCP configuration, other skills and project files alone. Installation and the bundled references work offline. Later tasks may need project tools, live services or separate permission.

If you installed the previous version with a project or custom location, repeat that option on both commands. Otherwise the location is your account's `~/.config/opencode` directory.

| Option | Purpose |
| --- | --- |
| `--agent` | Include the selectable OpenCode primary. Omit for an existing primary that can delegate. |
| `--upgrade` | Back up and replace matching components from earlier builds, including the reverse engineering update. Leave current components in place and refuse modified or unrecognized files. |
| `--check` | Verify the chosen installation without changing it. |
| `--dry-run` | Check destinations and conflicts without installing. |
| `--project "path/to/project"` | Install into an existing project's `.opencode` directory. |
| `--config-root "path/to/config"` | Choose a custom configuration root. |
| `--core-only` or `--game-only` | Update just one component. Use the matching pair for automatic task routing. |

If you need to roll back, wait for active work to finish, move just the newly installed components out of the skills directory and restore the previous components from `.local-ams-backups/prior-*` under the configuration root. Leave other skills and your project's `.local-ams` history in place.

## Where work files go

Open the project folder and use Local AMS as usual. File organization is active for every AMS assignment. The core gives each attempt its own work ID, even when a different model retries it. It leaves existing source, assets, build outputs, permanent tests and package layouts where the project expects them.

| Project folder | Contents |
| --- | --- |
| `tmp` | Short-lived scratch files and tool caches |
| `tmplogs` | Test output, diagnostics and traces |
| `test-tools` | Temporary test utilities |
| `scaffolding` | Tools needed throughout development |
| `tmpartifacts` | Other intermediate files |
| `dependencies` | Local dependencies when the package manager supports that layout |
| `.local-ams` | Private coordination, history, map, evidence, blueprint and archives |

The project also has a private inventory named `.project-hygiene-…json`. Keep it with the project. Back it up with the private records. Exclude local records and temporary output from commits, shared builds and cleanup utilities. If you already use Project Hygiene, Local AMS can reuse its matching inventory. Avoid running two cleanup processes together.

Local AMS directs workers to use its command runner for tools that can write files. The runner redirects temporary folders for processes it launches and refuses drive roots. It leaves your computer's global settings alone. A program can still use a hardcoded path, and a harness can write its own logs outside the project. For strict containment use a filesystem sandbox with the project as its only writable location. Sessions outside Local AMS do not inherit these controls.

### Compress once the work is finished

Workers can flag disposable test output for later review. Files remain in place while work is active, including retries and checks. Ordinary cleanup leaves nominated files alone. At final acceptance, the agent considers whether anything still needs each original and records a reason for the files it selects. Uncertain files stay unpacked. There is no timer or unattended purge.

Before writing a ZIP, AMS samples the selected data in memory. It skips tiny files, common compressed formats and poor candidates. It verifies the archive and replaces originals only if the savings justify it. Archived text can be read directly. Restoring leaves the ZIP intact and prevents automatic repacking of the same unchanged files.

> Find the old compatibility test log and show me the lines around the first failure. Read them from the archive if possible.

For older folders, ask the agent to review the files and references first. Existing unclassified folders stay untouched. Storage operations are local. A ZIP stored on the same drive still needs a backup elsewhere.

| Ask Local AMS for | What happens |
| --- | --- |
| ProjectManifestAudit | Review unknown files, dependencies and classifications without changing them. |
| ProjectClean | Preview eligible leftovers from completed work. Authorized cleanup moves them to recoverable quarantine. |
| ProjectDoneClean | After you declare the entire project finished, audit first and review all explicitly disposable artifacts, including tracked ones. |
| Restore a batch | Check for conflicts and recover the selected archived or quarantined files. |

Use the names in chat. Some apps also support slash commands. Quarantine alone does not reclaim space.

## History and rebuilding

Three records answer different questions.

| Ask | Record |
| --- | --- |
| Where is this feature implemented and what calls it? | The code map links behavior, source and intended contracts. |
| Why did we change it and what failed before that? | The work journal records objectives, checkpoints, decisions, attempts, outcomes, evidence and file references across runs. |
| How would I build it again? | The versioned blueprint records requirements, architecture, components, contracts, data, dependencies, configuration, inputs, assembly, tests and operations. |

> Start with the blueprint in docs/design.md. Preserve that version, track our decisions and update the rebuild instructions as the project changes.

AMS keeps the starting document as a historical reference. It records changes in its own versioned blueprint. It can also develop the blueprint from the project and your requirements when you have no starting document. Product changes and material decisions trigger review before final acceptance. Ask for an earlier version, a decision and its rationale, or a Markdown copy of the current design. Long records can be read one section at a time.

> Show me the decision that changed save compatibility. Find the original requirement, the affected checks and any later reversal.

On upgrade AMS can recover existing worker receipts and the last saved run. It cannot reconstruct discarded conversations or actions an earlier tool never recorded. Accurate coverage depends on workers reporting changes. Native command arguments, credentials and raw transcripts should stay out of the journal. Keep private records protected.

### Make and test a recovery package

> Prepare a private recovery ZIP from the approved source, build scripts, tests, lockfiles and assets. Include the blueprint and work history. Report omitted inputs, then restore into a new folder and verify the build there.

The agent reviews the exact file selection, compares it with Git when available and creates a verified ZIP under `.local-ams/rebuild/`. It includes selected files, earlier design revisions and a portable journal. Original scratch archives, the live database, Git history, separate data backups and external services remain separate. Keep a verified copy on another protected drive. Recovery ZIPs are unencrypted. Treat the package as private even if the software is public.

A verified ZIP proves the selected bytes survived. A successful rebuild requires a separate clean build and behavior checks. Ask for a rehearsal before relying on it. For reconstruction without the original source, have a fresh worker implement from the blueprint and compare results against the recorded acceptance examples. Record missing details and repeat only the checks affected.

## Projects with several deliverables

Describe the outcome, how you will know it works and any limits. Local AMS can track a larger project across multiple assignments. You can still ask for a quick fix without setting up a project plan.

> Use Local AMS to track this as one project. Add CSV export, update the help page and give me a sample file. Check that fields containing commas and accented characters survive a round trip. Keep the work local.

The coordinator records each requirement. Local work starts with one specialist by default. Ask for “up to two workers” to let independent tasks run together. You can change the count mid-project. Lowering it lets active workers finish.

In frontier mode, “use a swarm” or “Zergling Rush” asks AMS to fill available capacity and immediately pick up newly independent work. This can increase usage considerably. Swarm is unavailable in local and local-frontier modes. The app must already support your chosen service and concurrent workers. The ledger never signs you in or changes providers.

Workers can investigate separate questions or edit separate areas. Shared changes and final verification still wait their turn. If the export works but the help page is missing, the project stays open. If the file format changes, the coordinator revisits the checks that depended on it. A fresh reviewer checks the final result against your original request.

For smaller coding jobs the agent also tracks the requested result. Discovery alone cannot complete a fix. When a file recorded as a test input changes, AMS flags the affected check for review. For instance, a settings screen may update correctly while reopening the app still loses the setting.

The development loop draws on [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack). It uses focused experiments, reusable regression checks, performance comparisons and explicit decision records. Specialists consult the relevant methods on demand. The existing coordinator handles continuation, with one active worker. No additional model, scheduled job or pstack installation is needed.

### When a test keeps giving the wrong result

Suppose an export should contain six rows and repeatedly returns five. The first wrong result leads to a focused repair. If the check still returns five, the worker tries a different evidence-backed fix. **If the third run is still wrong, an independent reviewer examines the test and its scaffolding before anyone runs it again.**

The reviewer checks the expected result, sample data, mocks, setup, and the exact program being tested. The fixture might contain only five rows. The program might be skipping the last row. The reviewer leaves the original assertion intact. The next repair worker receives the three results, both attempted fixes and the reviewer’s findings. Running a larger test suite cannot override a known hold. After a justified correction, the worker checks the affected behavior once. If it still fails, Local AMS holds that check until new evidence changes the diagnosis. Other independent work can continue.

Only an observed wrong result from running code counts. Missing code, missing tools and failed setup get separate diagnoses. A program can exit successfully and still produce bad output. A verified pass clears that check's failure history for counting purposes. Earlier attempts remain in the work history.

The agent records what it actually observed, including checks run through the app's own tools. Local AMS cannot see commands an app runs privately or results the agent never reports. This safeguard follows a particular behavior across workers and restarts. It doesn't limit project length, tokens or the number of different checks.

### Reviews and recovery

Ask for a review with **no project writes** when even private tracking files are off limits. The agent reports its findings in the session. A normal review can still use private project records while keeping your source unchanged.

For a review with fixes, ask the agent to inspect first, repair confirmed issues and check the result. For an inspection alone, it leaves the product untouched.

When a response goes missing, the coordinator checks whether the original process is still running and reconciles its work before retrying. A blocked final review waits for evidence that something changed. If an input changes, only the work that depends on it needs a fresh check. The agent reports unrelated problems it reproduced on the original version separately.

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

Reverse engineering assignments run one at a time. You can ask in plain language and let it choose each role.

1. **A41 investigates.** It records where it found each clue and separates observations from guesses. For example, several values might change between saves. A change from 3 to 4 alone cannot establish which value tracks the level.
2. **A42 checks the findings independently.** In the dedicated reverse engineering workflow, once A41 submits its findings, Local AMS automatically gives a fresh reviewer a reference to the saved findings and checks that they stay unchanged during review. A42 checks the original evidence without editing it and reports which claims hold up, which fail and which remain uncertain.
3. **A19 verifies the result.** After any requested corrections and rechecks, a fresh verifier compares the whole result with your original goal. A completed review can still uncover errors. For a claim discovered in another workflow, the coordinator assigns the independent review explicitly.

For an **audit only**, provide the existing claims and their original evidence. Local AMS starts with A42 and skips repairs. A19 checks whether the report covers your request, even when the report finds mistakes.

> Use Local AMS to audit only the attached description of our save format against these sample saves. List any unsupported claims and show the evidence. Leave the description and saves unchanged.

### Using REA without an MCP server

Only the two RE roles look for [REA by morluto](https://github.com/morluto/rea). If the [REA CLI](https://github.com/morluto/rea/blob/main/docs/getting-started/cli.md) is available, trusted and permitted, the worker runs it directly. It looks up relevant commands in small groups, keeps large reports in authorized files and passes the next worker only the details it needs. This also lets a worker discover new commands as you update REA.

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

Shared game resources have one owner at a time. A specialist combines that worker's assignment and authority with a focused method, a check and access to the full original source for that topic. The ordinary native skill discovery path remains available for new tools and other domains.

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

Run these PowerShell examples from the actual project directory. They assume a global OpenCode installation. They are useful for inspecting a route or debugging a worker report. They are unnecessary for normal playtesting and development.

```powershell
$skills = Join-Path $HOME ".config\opencode\skills"
$games = Join-Path $skills "local-ams-gamedev\scripts\games.py"
$core = Join-Path $skills "local-ams\scripts\ams.py"
py -3 $games route godot --query "jump buffer"
py -3 $games brief godot-characterbody-2d --root .
py -3 $games read godot-characterbody-2d --find "floor"
py -3 $games brief bevy-save-load
$state = py -3 $core status | ConvertFrom-Json
$state
if ($state.run) { py -3 $core history --limit 3 }
```

## About the game pack

[Game Dev Agentic Skills by Divergent AI](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) supplies 100 Godot topics, 83 Bevy topics and a shared reader. All the original guides, references and scripts are included offline under [LGPL v3](licenses/LGPL-3.md). You can read a topic without running any of its example scripts.

The installer has been tested in temporary Linux folders and the game workflow has been exercised in headless Godot. The other app setups use their documented skills folders. Actual delegation and editor connections depend on your installed app and permissions.

## Remove Local AMS

Wait for active workers and tools to finish. Use the same installation folder and component options as before. For example, to preview removing both skills and the optional OpenCode primary from the default location, run

```powershell
py -3 Install-Local-AMS-Integrated.py --uninstall --agent --dry-run
```

Check the paths, then repeat without `--dry-run`. Omit `--agent` to keep the primary. Use `--core-only` or `--game-only` to remove just that skill. Include your original `--project` or `--config-root` option for a custom location.

The installer moves recognized, unchanged components to `.local-ams-backups/removed-*` in the configuration folder. It stops if a selected component has custom changes. Project history, app settings and previous backups stay in place. Only one installer can change a location at a time. If another update is running, wait for it to finish and try again.
