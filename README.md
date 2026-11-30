
# Intro
This repository is devoted to be an exercise playground to learn and understand the concepts of opencode and coding agents.

There is also some python code to experiment with LLM-Hosting and framework providers.

# Opencode Setup and Useful Commands

## Inspecting Installation
```
curl -fsSL https://opencode.ai/install \
  -o /tmp/opencode-install.sh

less /tmp/opencode-install.sh

bash /tmp/opencode-install.sh
```

## Opencode auth seting behavior
Suppose you have
```
~/code/some-project/
├── opencode.json
└── auth.json
```
and you run OpenCode there, then later in some other dir. In the other directory you can still use that auth settings from `some-project` since OpenCode moves the auth.json data to OpenCode's global auth-data-file:
```text
~/.local/share/opencode/auth.json
```

### opencode.json
If you later override the conflicting keys in the project file. For a key-set in both files, the project value wins. For example, your project’s "model" replaces a global "model"

To restrict which providers load. This keeps global providers out of the picker:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "enabled_providers": ["azure-foundry-tenant1", "azure-foundry-tenant2"]
}
```

With enabled_providers set, only the listed providers are enabled and all others are ignored. The reverse, disabled_providers, blocks specific ones. If a provider is in both lists, disabled_providers wins.

## Useful Command and Settings
```
opencode debug paths # To list global paths

opencode auth list # List used auth files

opencode debug config # prints the merged effective explicit configuration (It doesn't give perfect provenance for every property, but it's useful for seeing the end result).

opencode debug skill # list skills that were discovered.

opencode mcp list # check available mcp servers (the list shows mcp servers that opencode is connected to)
```

### Tool and File Permission Control
Nice overview: https://github.com/anomalyco/opencode/blob/dev/packages/web/src/content/docs/permissions.mdx#available-permissions

### OpenCode Session
- switch reasoning: `/variants`
- switch agents (mode) `/agents` -> default options `build` and `plan`
- select specific skill `skills`
- pres `Esc` twice to interrupt current generation session

### Env Var Setting
```bash
# Set path to your desired auth file.
OPENCODE_AUTH_PATH
```

### MCP
Some servers like ms-learn, offers parameters to control MCP-behavior, e.g. `https://learn.microsoft.com/api/mcp?maxTokenBudget=2000`

Add to your `opencode.json`:
```JSON
"mcp": {
    "ms-learn": {
      "type": "remote",
      "url": "https://learn.microsoft.com/api/mcp",
      "enabled": true,
      "oauth": false
    }
  }
```

There are two types:
- "local" — OpenCode launches the MCP server as a local process, communicating over stdio.
- "remote" — OpenCode connects to an already-running MCP server over HTTP.

### Skills
Global skills `~/.config/opencode/skills/<name>/SKILL.md`<br>
Project specific skills  `.opencode/skills/<name>/SKILL.md`<br>
There is support for `.claude/skills` and `.agents/skills`

Assuming that the ms-learn mcp server is configured, you can add skills to improve the usage of the mcp server.
Create `.opencode/skills/microsoft-docs/SKILL.md` and paste to `SKILL.md` the content from [ms-learn skill.md](https://github.com/MicrosoftDocs/mcp/blob/main/skills/microsoft-docs/SKILL.md)

### ShortCuts
To expand the diff shown in OpenCode permission/approval prompt type `Ctrl+f`, however, this won't propagate in VS Code to OCode process and triggers instead the terminal find functionality. To skip this functionality add in local repo in `.vscode/settings.json`:
```
{
  "terminal.integrated.commandsToSkipShell": [
    "-workbench.action.terminal.focusFind"
  ]
}
```

## Concepts

### Executable and Config File locations
```
~/.opencode/bin/opencode
    executable

~/.local/share/opencode/auth.json
    authentication credentials

~/.config/opencode/
    global configuration
```

### Custom Tools
OpenCode supports custom JavaScript/TypeScript tools, where a filename becomes the tool name [Source](https://opencode.ai/docs/custom-tools).<br>
You can place tools under:
```
Project:
.opencode/tools/my-web-search.ts

Global:
~/.config/opencode/tools/my-web-search.ts
```

### MCP vs Skills
MCP is a tool/capability that an agent can have and skill-files show the agent when and how to use the capability.