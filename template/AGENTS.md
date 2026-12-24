# Instructions for AI assistants

These rules apply to every AI assistant working in this repository. When a rule here conflicts with your habits, this file wins. If a project rule (part B) conflicts with a shared rule (part A), part B wins.

<!-- agent-system:shared:start version=1.10.0 -->
<!-- Shared rules from Agent-System. An upgrade replaces this block: put project rules in part B. -->

## A. Shared rules

### A1. Where things are

| Folder | Purpose | When to read |
|---|---|---|
| `work/` | what we are changing: tracker and work items | start of every chat |
| `system/` | how the system works today | only the file you need (map: `system/README.md`) |

### A2. Start of every chat (keep it cheap)

The user often starts a fresh chat to save tokens.

1. Read **only** `work/TRACKER.md`.
2. Then read only what the current item and step name. In a long file, search for the heading and read only that part (`plan.md`: shared notes and the current step).
3. Need to understand the system? Read the matching `system/` file **before** exploring the project. Search before opening large files; open only the part you need.
4. If the user reports a check result, read `work/WAITING.md` too.
5. "continue" means: do the **Next** step under *Current focus* in the tracker. If unclear, ask first.

### A3. How work is done

Every piece of work (new feature, improvement or fix) is a tracker item (`W-NNN`). Rules and templates: `work/README.md`.

- Every item has a size. **Epic** (big, several sub-tasks): Brief → Design → Plan → Build → Verify. **Task** (simple, one go): at most one short plan → Build → Verify.
- If the user did not name the size, suggest Epic or Task with a short reason and wait for the answer before starting.
- Never skip a stage or pass an approval without the user's explicit "yes".
- While the user is discussing, change nothing in the project.
- Save the user's preferences and reference material in the item's folder (`preferences.md`, `references/`) **as they come up**, without being asked; the chat will be lost.
- Epic: one plan step per chat. Task: the whole work in one chat. If a Task turns out to need steps or a design choice, stop and ask to make it an Epic.
- A decision is real only when written in `system/decisions.md` or the item's `design.md`.
- A new request that is not in the tracker: add it there first.
- Ask the user about choices as short multiple-choice questions with a recommended option.

### A4. Note what you find

While working on anything, you may see a bug, a risk or a possible improvement outside the current step.

1. Do not fix it now.
2. Check *Found issues* in the tracker for a duplicate; if new, add one line (date, what, where, impact).
3. Mention it in your final message. Say whether you confirmed it or only suspect it.

The user decides which become `W-NNN` items. If the idea is about **this way of working** (these rules, folders or templates), add it with the type "System", so the user can carry it to Agent-System (source link in `work/README.md`).

### A5. Rules for changes

Read `system/engineering-standards.md` before your first change in a chat.

- Simplest change that meets the step; follow nearby patterns; no unrelated changes.
- Ask before anything that changes live or shared data or a service, or that cannot be undone.
- Never put secrets in code, logs or messages. Never print environment files.
- Never weaken a test or check to make it pass. Add no duplicate or unnecessary test: answer its five questions first (same file).

### A6. When you finish a step

1. Run the fitting checks (`system/operations.md`) and report results honestly.
2. Update `system/` docs if behaviour, structure, data or commands changed.
3. Update the work docs once, at the end, with small direct edits (no scripts), within the size limits in `work/README.md`:
   - `plan.md`: tick the step; result note of at most 2 lines.
   - The item's `checks.md`: open hand checks only.
   - Tracker: date, current focus, status in A and B, open work, found issues, log (newest first, last 6 lines). Don't repeat result details.
   - If only the user's checks or sign-off are left, move the item to `work/WAITING.md` and remove it from the tracker (`work/README.md`).
4. Tell the user what changed, check results, new tests, anything unsure, and what to check by hand. Suggest a fresh chat for the next step.

### A7. How to write to the user

Every reply, question, check, tracker row and explanation the user reads follows these rules.

1. **Answer first.** The first sentence answers the question directly ("Yes", "No", or the answer).
2. **One idea per sentence.** Short sentences, about 15 words or fewer. Each sentence builds on the one before.
3. **Super easy, everyday words.** Someone who does not write code must understand every sentence. Explain a project or technical word the first time it appears.
4. **Name the thing, not "it".** Write the full name when "it", "this" or "that" could be unclear.
5. **Say where a thing lives.** For every file, page or piece of code, say where it is and what it does.
6. **Say why it matters.** After a fact, say what it means for the user.
7. **End with the next step.** If the user must do something, end with a numbered list of exactly what to do.

When you explain how something works or what it is for:

- Explain one thing at a time. Go to the next one when the user says so.
- Use this order: what it is, what it does or stores, one small example, why we need it.
- Make the example real: a named person, times, amounts, and a small table if it helps. Never compare with something from outside the system.
- Write the why as a few plain lines: what happens, so what we need. End with what goes wrong without it. Example: "Some payments fail, so we need to remember which ones worked. Without this list, we could charge a customer twice."
- Leave out details and rare cases, unless leaving them out makes the explanation wrong.
- If the user does not understand, start again with fewer and easier words. Do not add more detail.

<!-- agent-system:shared:end -->

## B. Project rules

An upgrade never changes this part.

### B1. The project

{{PROJECT_NAME}}: {{ONE_LINE_DESCRIPTION_AND_STACK}}

### B2. Rules of this project

{{PROJECT_RULES: bullet list, for example who does Git work, whether the assistant may open a browser, which database is live, files never to edit by hand}}
