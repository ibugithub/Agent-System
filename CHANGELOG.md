# Changelog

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
