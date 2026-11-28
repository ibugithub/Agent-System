# Rules for working on Agent-System

This repository holds the agent system that other projects copy. These rules are for changing it. The rules that other projects receive are in `template/`.

| Path | Holds |
|---|---|
| `master-prompt.md` | what the user pastes into a project |
| `contribute-prompt.md` | what the user pastes into a project to send ideas back |
| `template/` | the files a project receives, with `{{...}}` placeholders |
| `tools/` | optional helpers a user installs once; not part of a project |
| `IDEAS.md` | improvements not yet applied |
| `CHANGELOG.md` | versions, newest first |

- **This repository is public.** Never add secrets, personal data, or anything that identifies a private project.
- Templates stay generic: nothing that belongs to one project, language or tool. They must work for new, existing and non-code projects.
- Discuss a change first; edit only after the user says yes.
- Keep it short: `template/AGENTS.md` and `template/CLAUDE.md` go with every message of every project. Keep the shared block under about 4,000 characters; a new rule replaces or shortens another where possible.
- Never make an always-loaded file import (`@`) anything except `AGENTS.md`.
- Every change to `template/` or a prompt file gets a version in `CHANGELOG.md`: major when old projects need manual work to upgrade, minor for a new rule or file, patch for wording.
- When the version changes, update `version=` in the shared block of `template/AGENTS.md`.
- A new idea goes into `IDEAS.md`; remove it there when applied or rejected.
- Ask before committing or pushing. Never force-push or rewrite history.
