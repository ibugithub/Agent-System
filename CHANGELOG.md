# Changelog

## 1.12.0 — 2026-12-26

- A7 now starts with what the reader really wants to know. A reply gives the best answer to that need and keeps it the center.
- A7 now says to bring in information that makes the main point clearer or more complete, even if the user did not ask for it. This replaces "Give background only when the reader needs it".
- A topic that may matter later is saved in the work item's notes and mentioned in one line. If it affects the user's current decision, it is explained right away.
- Upgrading from 1.11.0: replace the shared block. The numbers of the later A7 rules moved up by 2, so update any project file that names a rule by its number.

## 1.11.0 — 2026-12-26

- A7 is now "How to write everything". It covers replies and all writing: documents, plans, checks, code comments and docstrings. It says to start with the main point, connect each sentence to the one before it, say whose change it is, put technical details after the simple explanation, never hide a cost or risk, and discuss one question at a time.
- When the user does not understand, A7 now says to find the missing piece and explain it in a new way. This replaces "fewer words, no more detail".
- Upgrading from 1.10.0: replace the shared block. If part B has its own writing rules, compare them with A7 and remove the repeated ones after the user agrees.

## 1.10.0 — 2026-12-24

- A7 "How to write to the user" now asks for super easy, everyday words that someone who does not write code understands, and says how to explain something: one thing at a time; what it is, what it does, a small real example, then why we need it; no comparisons with outside things; fewer words, not more, when the user does not understand. Shorter wording for the older rules.
- Upgrading from 1.9.0: replace the shared block.

## 1.9.0 — 2026-12-02

- New "Running tests" rules: a quick run while building that never counts as proof, and a full run at the end of every step; a run is green only when it says so itself; written time limits; plant the same faults before and after a change to shared test data; a saved test database has a key and one test against a fresh one.
- The "made-up data only" rule gets a guard in the test settings; data no test changes is prepared once per class.
- Upgrading from 1.8.0: replace the shared block; in `system/engineering-standards.md` add the two test lines and the "Running tests" section; in `system/operations.md` add the quick and full runs, the passed line and the time limits under Checks. Where nothing is tested automatically, leave them out.

## 1.8.0 — 2026-12-02

- New rule for changes "Solve the kind, not the case": a check for one value that is one example of a bigger kind becomes one rule for the whole kind, or extends the rule that already exists.
- New fifth question before a test, "Is it one of many?": a test that would need a copy for every new value is the wrong test.
- Upgrading from 1.7.0: replace the shared block; in `system/engineering-standards.md` add rule 11 to the rules for changes and the fifth test question, and change "all four" to "all five".

## 1.7.0 — 2026-12-02

- New shared section A7 "How to write to the user": answer first, short sentences, name things instead of "it", say where each file or page is and what it does, connect each sentence to the one before, explain inside words, say why a fact matters, end with numbered next steps.
- Upgrading from 1.6.0: replace the shared block. If the project has its own plain-language rule, keep it in part B or point it to A7.

## 1.6.0 — 2026-12-01

- New testing rules: follow the industry standard, and answer four questions before a test is added, so that no duplicate or unnecessary tests come in. Each step lists its new tests for the user.
- Upgrading from 1.5.0: replace the shared block; add the "Tests" section to `system/engineering-standards.md` (keep the project's own testing rules; leave it out where nothing is tested automatically) and update the tests line in its Definition of Done. Existing tests are not rewritten for it.

## 1.5.0 — 2026-11-30

- New structure rules: build as small systems with one job and a small entry point, used one way. Designs name the systems and how they connect.
- Upgrading from 1.4.0: replace the shared block; add the "Structure: small systems" section to `system/engineering-standards.md` (keep the project's own rules); add the "Systems" line to `work/templates/design.md`.

## 1.4.0 — 2026-11-29

- Work has a size, separate from its type: **Epic** (brief, design, plan, one step per chat) or **Task** (at most one short plan, one tracker row, finished in one go). The assistant asks the size unless the user names it.
- New template `work/templates/task.md`; `bugfix.md` is now the plan of a FIX Task, without numbered steps.
- The tracker lists only work that is not started or that the assistant has not finished. Items waiting only for the user's checks move to the new `work/WAITING.md`; finished items are deleted, not marked done. The tracker has no Summary section, states the next free ID, and marks items waiting for the user with `👤`.
- Upgrading from 1.3.0: replace the shared block; update the rules in `work/README.md`; add `task.md` and `work/WAITING.md`; update `bugfix.md` and `plan.md`. In the tracker: add a Size column at the end of section A (`—` for existing items), the Size line and the new section B heading; update the header lines and legend; set the next free ID above every ID ever used; after the user agrees, move items that wait only for checks to `WAITING.md`, delete finished rows, and move anything still open in the Summary to open work before removing it.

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
