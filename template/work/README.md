# Work

Where problems, features and fixes are solved. Current state: [TRACKER.md](TRACKER.md).

```
work/
  TRACKER.md                 summary, current focus, items, steps, open work, found issues, log
  templates/                 copy these
  items/W-001-short-name/    created when an item starts
      brief.md    what and why            (user approves)
      design.md   options and the choice  (user approves)
      plan.md     steps and progress      (user approves)
      preferences.md, references/         what the user said and showed
```

- A **FEAT** or **IMP** item is one chunk: big enough to solve the whole problem well, split into steps that each fit one chat.
- A **FIX** needs only `plan.md`, from `templates/bugfix.md`. If it needs a design choice, treat it as IMP.
- An item gets the next free ID when it enters the tracker.
- `plan.md` holds step detail; the tracker lists the same steps in short form (section B). Update both together.
- When done: mark the item ✅ in section A, remove its steps from section B, and move lasting facts to `system/`. In the tracker, shorten the item's row to one line and delete its open-work rows (move anything still open to a new item). Don't read or search a finished item's folder unless the user asks.
- Temporary item docs (such as a description of how things were before): read them only when a step names them; once their job is done, write "Reference only" at the top.
- Current focus: one short bullet per active item (built, what is left, who acts next). Keep it brief; every chat reads this file.
- Found issues (section D): notes only, not agreed work. When the user picks one, give it an item ID in section A and delete the line. Delete lines the user rejects.

## Size limits (they save tokens)

Every chat reads the tracker, and an opened file is resent with every later message.

- `TRACKER.md`: at most about 8,000 characters. Current focus: one or two lines per item.
- Long checklists and notes go in the item's folder (`checks.md`), with a link from the tracker. `checks.md` holds open checks only.
- Log: one short sentence per line. Details belong in `plan.md`.
- Delete closed rows in open work and rejected found issues; remove a finished item's steps.

## Agent system source

https://github.com/ibugithub/Agent-System — when the user asks to upgrade the agent system, follow its `master-prompt.md`; to send system ideas back, its `contribute-prompt.md`. Use a fresh clone of it.
