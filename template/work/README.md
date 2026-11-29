# Work

Where problems, features and fixes are solved. Current state: [TRACKER.md](TRACKER.md).

```
work/
  TRACKER.md                 current focus, items, steps, open work, found issues, log
  WAITING.md                 built items that wait only for the user's checks
  templates/                 copy these
  items/W-001-short-name/    created when an item starts
      brief.md    what and why            (user approves)
      design.md   options and the choice  (user approves)
      plan.md     steps and progress      (user approves)
                  a Task has at most this file
      checks.md                           open hand checks
      preferences.md, references/         what the user said and showed
```

- **Type** (FEAT, IMP, FIX) says what the work is. **Size** (Epic, Task) says how it is run. Any type can be either size.
- **Epic:** big work that needs proper planning and has sub-tasks. One chunk, big enough to solve the whole problem well, split into steps that each fit one chat. Brief, design and plan are each approved. Tracker: a row in A, its steps in B.
- **Task:** simple work finished in one go. No planning, or one short `plan.md` (from `templates/task.md`; a FIX uses `templates/bugfix.md`), approved once. No brief, design or steps. Tracker: one row in A, nothing in B. Create its folder only if it needs a plan or has open checks (`checks.md`).
- **Choosing the size:** the user may name it. If not, suggest one with a short reason and wait. Write it in the Size column of section A (`—` = not chosen yet; ask when the item is picked up).
- A Task that turns out to need steps or a design choice: stop and ask to make it an Epic.
- An item gets the next free ID when it enters the tracker (the tracker states it).
- For an Epic, `plan.md` holds step detail; the tracker lists the same steps in short form (section B). Update both together.
- **Keep the tracker clean:** it lists only work that is not started or that the assistant has not finished. When only the user's checks or sign-off are left: make sure every open check is in the item's `checks.md` (or an unticked `- [ ] Verify…` line in `plan.md`), add one row to [WAITING.md](WAITING.md), and delete the item from the tracker (row, steps, focus bullet, open-work rows, log lines). Don't read `WAITING.md` unless the user reports a check or asks about waiting items.
- When the user reports a pass: record it in the item's files and delete that line from `checks.md`; once all pass and they sign off, delete the `WAITING.md` row. On a fail: delete that row and put the item back in the tracker as open work.
- `checks.md` holds open hand checks only, as a numbered list (`1. …`). In the tracker, `👤` in a Status cell marks a backlog item that waits for the user's decision or test.
- When done: delete the item's rows from `WAITING.md` and the tracker (move anything still open to a new item) and move lasting facts to `system/`. Don't read or search a finished item's folder unless the user asks.
- Temporary item docs (such as a description of how things were before): read them only when a step names them; once their job is done, write "Reference only" at the top.
- Current focus: one short bullet per active item (built, what is left, who acts next). Keep it brief; every chat reads this file.
- Found issues (section D): notes only, not agreed work. When the user picks one, give it an item ID in section A and delete the line. Delete lines the user rejects.

## Size limits (they save tokens)

Every chat reads the tracker, and an opened file is resent with every later message.

- `TRACKER.md`: at most about 8,000 characters. Current focus: one or two lines per item.
- Long checklists and notes go in the item's folder (`checks.md`), with a link from the tracker.
- Log: one short sentence per line. Details belong in `plan.md`.
- Delete closed rows in open work and rejected found issues; remove a finished item's steps.

## Agent system source

https://github.com/ibugithub/Agent-System — when the user asks to upgrade the agent system, follow its `master-prompt.md`; to send system ideas back, its `contribute-prompt.md`. Use a fresh clone of it.
