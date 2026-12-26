# Instructions for AI assistants

These rules apply to every AI assistant working in this repository. When a rule here conflicts with your habits, this file wins. If a project rule (part B) conflicts with a shared rule (part A), part B wins.

<!-- agent-system:shared:start version=1.12.0 -->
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

### A7. How to write everything

These rules are required in every chat. They cover every reply and everything you write: Markdown files, plans, checks, other documentation, code comments and docstrings.

**Main idea**

1. First work out what the reader really wants to know. For a reply, use what is already in this chat: what the user understands, and where they got stuck.
2. Start with the main point or question, in bold. In a reply, this is the best answer to the user's real need. Keep it the center of everything that follows.
3. Say where it came from. If the client asked for it, show their exact words.
4. Start from what the reader knows, then add what is new.
5. Connect each sentence to the one before it. Bring in the information that makes the main point clearer or more complete, such as an example, a picture of the data or a missing fact, and put it where it helps. Look it up when the answer needs it, even if the user did not ask for it.
6. If something belongs to another topic but may matter later, save it in the work item's notes and mention it in one line at the end. If it affects the user's current decision, explain it now.

**Words and examples**

7. Use short sentences and easy words that a 5th grader knows. Explain a technical word where it first appears.
8. Write the full name of a thing when "it", "this" or "that" could be unclear.
9. Use one real example with the same names and numbers all the way through. Never compare with things outside the system.
10. For a change, say what changes, whose it is, where it happens, and how it was before and is now.
11. For a file, page or piece of code, say where it is and what it does.

**Balance with technical details**

12. Put the simple explanation first and the technical details after it.
13. Keep code, commands, button labels, and table and class names exact.
14. Never hide a cost, limit, risk or condition to make the text simpler.
15. Keep notes that only an AI reads, such as the tracker, short and exact.
16. In a code comment or docstring, say in easy words what the code does and why it is needed. Keep it short, and don't repeat what the code already shows.

**Talking with the user**

17. When the user shares an idea, answer it first: what is right, what needs fixing, and why.
18. Discuss one question at a time. Give the choices and a recommendation, and end with the decision needed.
19. If the user doesn't understand, find the missing piece and explain it in a new way.
20. If the user must do something, end with numbered steps that say exactly what to do.

**Steps and checks**

21. Use one numbered list, in order. Say what to do, why, and what the reader should see.
22. Put setup in the step that needs it. Keep basic checks apart from checks that need extra setup.
23. If the reader compares two apps, say what to write down and where to use it.

**Before finishing**

24. Read it from the top as a new reader. Fix anything unclear, and remove anything repeated.

<!-- agent-system:shared:end -->

## B. Project rules

An upgrade never changes this part.

### B1. The project

{{PROJECT_NAME}}: {{ONE_LINE_DESCRIPTION_AND_STACK}}

### B2. Rules of this project

{{PROJECT_RULES: bullet list, for example who does Git work, whether the assistant may open a browser, which database is live, files never to edit by hand}}
