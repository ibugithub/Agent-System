# Agent-System

A small file system that makes building with AI assistants cheaper and steadier. A new chat reads one tracker, then only what the current step needs.

## What a project gets

| File or folder | Purpose |
|---|---|
| `AGENTS.md` | rules for every assistant: shared part (upgradable) and project part |
| `CLAUDE.md` | Claude-only rules; imports `AGENTS.md` |
| `work/` | tracker, work items, templates |
| `system/` | how the project works today |

## Use it

Open [master-prompt.md](master-prompt.md), copy the part below the line, and paste it into a chat opened in your project. The same prompt handles new projects, existing projects and upgrades.

## Improve it

1. An assistant notes a "System" finding in a project's tracker.
2. Paste the part below the line in [contribute-prompt.md](contribute-prompt.md) into that project. After your approval it adds the idea to [IDEAS.md](IDEAS.md).
3. When it proves useful, change `template/`, raise the version in [CHANGELOG.md](CHANGELOG.md), and try the prompt in an empty folder.

Rules for changing this repository: [AGENTS.md](AGENTS.md).
