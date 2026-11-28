# Changelog

## 1.3.0 — 2026-11-28

- Token-saving rules: read only the needed part of long files; update work docs once with direct edits; 2-line result notes; no result details repeated in the tracker.
- Finished items: shorter tracker rows, and their folders are not read or searched unless asked. Temporary item docs are read only when a step names them.
- `README.md`: new "Keeping cost low" habits.
- New optional tool `tools/token-report/` (Claude Code only): reports what each prompt cost. Installed once per computer; projects do not receive it.
- Upgrading from 1.2.0: replace the shared block; in `work/README.md` extend the "When done" line, add the temporary-docs line and the `checks.md` sentence; update the result line in `work/templates/plan.md` and add one to `bugfix.md`.

## 1.2.0 — 2026-11-28

- Projects now hold the Agent-System link in `work/README.md`, so asking to upgrade or send ideas back is enough.
- Upgrading from 1.1.0: add the "Agent system source" section to `work/README.md`.

## 1.1.0 — 2026-11-28

- New `contribute-prompt.md`: sends a project's "System" findings to `IDEAS.md`.
- Upgrading from 1.0.1: only the version in the shared block changes.

## 1.0.1 — 2026-11-28

- The feature template moved to `work/templates/feature.md`, so every project keeps it.
- Setup instructions are `<!-- setup: -->` comments that the prompt removes.
- The prompt copies files with a command, and accepts a ZIP download if cloning fails.
- Upgrading from 1.0.0: add `work/templates/feature.md`, add the new-feature sentence to `system/README.md`, and delete leftover setup instructions.

## 1.0.0 — 2026-11-28

First version.

- Shared and project parts in `AGENTS.md`.
- `work/` tracker, item templates and approval stages.
- `system/` documentation skeletons.
- Size limits to keep token cost low (tracker, system files, shared rules).
- Rule: note found issues and system ideas instead of fixing them at once.
- `master-prompt.md` for new projects, existing projects and upgrades.
