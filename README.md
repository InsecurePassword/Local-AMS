# Local AMS 1.0

Give your coding agent a goal. Local AMS breaks the work into tasks, sends each one to a specialist, and asks a fresh agent to verify the result. It runs **one worker at a time**, so you can use it with a single local model.

**[Download Local AMS](https://github.com/InsecurePassword/Local-AMS/raw/refs/heads/main/Local-AMS-Integrated.zip)** · [Read the guide](Local-AMS-Integrated-Guide.md) · [AI installation instructions](START-HERE.md)

Use it for coding, bug fixes, reviews and game development. For [projects with several deliverables](Local-AMS-Integrated-Guide.md#projects-with-several-deliverables), Local AMS tracks what still needs work and what has passed its checks.

**If the same behavior gives the wrong result three times**, Local AMS pauses that check and sends the test and its setup to an independent reviewer. Missing code and tools are diagnosed separately. [How repeated failures are handled](Local-AMS-Integrated-Guide.md#when-a-test-keeps-giving-the-wrong-result)

**Project hygiene is automatic in Local AMS.** Each worker gets dedicated folders inside the project. Old test output can be compressed once it is no longer needed. The [work history and rebuild blueprint](Local-AMS-Integrated-Guide.md#history-and-rebuilding) help you trace decisions and recreate a project later. [See how files are organized](Local-AMS-Integrated-Guide.md#where-work-files-go).

The core includes [FFXIV Dalamud plugin development](Local-AMS-Integrated-Guide.md#ffxiv-dalamud-plugin-development) and [reverse engineering](Local-AMS-Integrated-Guide.md#reverse-engineering). Both load on demand. No separate skills or MCP server are required.

All **184 Godot, Bevy, and shared topics** in the game pack come from [Game Dev Agentic Skills](https://github.com/thedivergentai/Game-Dev-Agentic-Skills), created by [Divergent AI](https://github.com/thedivergentai) and its contributors. Local AMS loads their guidance as needed, so you only install the core and one game pack.

## Let your AI install it

Download the ZIP above and give it to an agent that can work with files on your computer. Tell it which app you use.

> Install Local AMS for OpenCode on this computer. Extract the ZIP, follow START-HERE.md, preserve my settings, and verify that the skills are available.

Replace **OpenCode** with your app's name. You can also name several apps and ask for one shared installation where possible.

## Install it yourself

You need [Python 3.10 or newer](https://www.python.org/downloads/) and an agent that can run commands. The full coordinator also needs permission to start subagents. An app with file and command access can use the game pack directly even without subagents.

Extract the ZIP and open a terminal in the extracted folder. Choose the setup that fits your app. On macOS and Linux, use `python3` instead of `py -3`. The same commands also update a previous supported installation.

### OpenCode

```sh
py -3 Install-Local-AMS-Integrated.py --agent --upgrade
```

Open your project, select **ams-orchestrator**, and describe what you want done. Your usual default agent stays in place. If you already use a primary that can delegate, you can omit `--agent` and ask that primary to use Local AMS.

### Codex, Gemini CLI, Qwen Code, Cursor, GitHub Copilot, Pi, Kilo Code, Goose and more

If your apps read `~/.agents/skills`, run this **once** for all of them. Otherwise use the [active skills location](Local-AMS-Integrated-Guide.md#other-setups) for each app.

```sh
py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.agents" --upgrade
```

Start a fresh session in your project. Use the first column to find your app. If it asks for permission to delegate work, enable subagents for the task.

| App | How to start |
| --- | --- |
| Codex CLI | Type `$local-ams` followed by your request. |
| Gemini CLI | Check `/skills list`, then ask Gemini to use Local AMS. |
| Qwen Code | Open `/skills`, look for `local-ams`, then describe your task. |
| Cursor | In Agent chat, type `/local-ams` and your goal, or ask for Local AMS by name. |
| GitHub Copilot CLI or VS Code | Open an agent session and ask it to use Local AMS for the current workspace. |
| Pi | Use `/skill:local-ams` with a subagent extension, or `/skill:local-ams-gamedev` for a game question. |
| Kilo Code, Goose, Windsurf or Devin Local | In an agent session, ask to use `local-ams` or `local-ams-gamedev` by name. |

### Claude Code and Cline

Use the command for your app in PowerShell, Bash, or Zsh.

| App | Install | Start |
| --- | --- | --- |
| Claude Code | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.claude" --upgrade` | Type `/local-ams` followed by your goal. |
| Cline | `py -3 Install-Local-AMS-Integrated.py --config-root "$HOME/.cline" --upgrade` | Enable Skills if needed, then ask Cline to use Local AMS in Act mode. |

**Using another app?** If it reads Agent Skills, install into the folder that contains its `skills` directory. See [other setups and troubleshooting](Local-AMS-Integrated-Guide.md#other-setups). For Ollama, LM Studio or another model server, install Local AMS in the coding app connected to the server.

## Try it

**Fix a bug**

> Use Local AMS to reproduce the crash when I reopen a saved project, fix the cause, and verify that old saves still load.

**Pick up a project**

> Use Local AMS. Find the last change to save loading, explain why we made it and continue from the last verified result. Keep the rebuild blueprint current.

**Build a project**

> Use Local AMS to build a local website preview, check it on desktop and mobile, and review its titles, links and search metadata. Keep it private.

**Update a Dalamud plugin**

> Use Local AMS to fix my FFXIV Dalamud plugin after the patch. Preserve my settings and test offline. Leave the game closed.

**Understand an old file format**

> Use Local AMS to compare these two saves from my game. Can you tell where the level number is stored? Show the evidence and flag any guesses. Leave the files untouched and don't run the game.

Local AMS uses the [REA command line](https://github.com/morluto/rea) when available and permitted. It falls back to local file checks when it can.

**Work on a game**

> Use Local AMS to fix double jumps when I press jump just before landing. Keep the current Godot version and movement feel. Test on a moving platform.

**Use the game pack on its own**

> Use local-ams-gamedev to review how my Bevy game saves progress. Explain what could go wrong if saving is interrupted. Don't change any files.

The game pack can work with [GDHarness](https://github.com/Aureliolo/gdharness) and [Godot AI](https://github.com/hi-godot/godot-ai) if you already use them. Both are optional.

## Credits

Local AMS uses the [MIT license](LICENSE). The bundled [Game Dev Agentic Skills](https://github.com/thedivergentai/Game-Dev-Agentic-Skills) collection by Divergent AI retains its [LGPL v3 license](licenses/LGPL-3.md).

Local AMS adapts selected engineering methods from [pstack](https://github.com/cursor/plugins/tree/0a7e681e52d45436846fd182ca728e7d5b5f7435/pstack) by **Lauren Tan (Poteto)**, including outcome checks, decision history and targeted verification. [MIT license](licenses/pstack-MIT.txt).

Thanks to [morluto and the REA contributors](https://github.com/morluto/rea) for the command-line tools and to [aicodeking’s LeanREA](https://github.com/aicodeking/leanrea) for inspiring the local fallback.
