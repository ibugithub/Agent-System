# Agent-System

A small file system that makes building with AI assistants cheaper and steadier. A new chat reads one tracker, then only what the current step needs.

## What a project gets

| File or folder | Purpose |
|---|---|
| `AGENTS.md` | rules for every assistant: shared part (upgradable) and project part |
| `CLAUDE.md` | Claude-only rules; imports `AGENTS.md` |
| `work/` | tracker, list of items waiting for your checks, work items, templates |
| `system/` | how the project works today |

## Use it

Open [master-prompt.md](master-prompt.md), copy the part below the line, and paste it into a chat opened in your project. The same prompt handles new projects, existing projects and upgrades.

## Keeping cost low

Habits for the person using it. Projects do not load this file.

- Name the size when you ask for work: "this is a task" (one go) or "this is an epic" (planned, in steps).
- Start a new chat after each task: every reply re-sends the whole chat.
- Use the strongest model only where it matters; match model and effort to the step, but do not under-power risky work.
- Choose model and effort at the start of a chat; switching midway can cost more.
- Do not resume a large chat after a long break; start a fresh one.
- Ask precisely (what to change, the expected result, when to stop) and send related points in one message.
- Turn off connectors and skills you do not use.

To see what each prompt costs, install the optional [token report](tools/token-report/README.md) (Claude Code only).

## Improve it

1. An assistant notes a "System" finding in a project's tracker.
2. Paste the part below the line in [contribute-prompt.md](contribute-prompt.md) into that project. After your approval it adds the idea to [IDEAS.md](IDEAS.md).
3. When it proves useful, change `template/`, raise the version in [CHANGELOG.md](CHANGELOG.md), and try the prompt in an empty folder.

Rules for changing this repository: [AGENTS.md](AGENTS.md).
