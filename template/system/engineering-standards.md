# Engineering standards

## Rules for changes

<!-- setup: these are defaults; adjust them to the project, and replace code-only lines for work without code -->

1. Write the simplest code that meets the step. Nothing "for later".
2. Clear, full names using the project's words: {{PROJECT_WORDS}}.
3. One function, one job. Aim for under 60 lines per function and 400 per file. Do not grow oversized files; split out the part you change if the step allows.
4. Shallow nesting (at most 3 levels); use early returns.
5. {{WHERE_RULES_LIVE: which part owns the important rules and checks, or delete this line and renumber}}
6. Follow the existing pattern. Use the framework's normal way first.
7. {{USER_FACING_TEXT_AND_LAYOUT_RULE, or delete this line and renumber}}
8. Comment the "why". Never swallow an error silently.
9. No new dependency unless truly needed; say why.
10. Check which data or service you are touching before any write (operations.md).

## Structure: small systems

The project is a set of small systems that together make the bigger one. Anyone should be able to understand it at any time.

1. A new feature or area gets its own folder, named after what it does.
2. Each system has one clear job and a small entry point. Others use that entry point, not its inner parts.
3. Bigger tasks are done by systems using other systems. The user of a system needs to know only what it does and how to call it.
4. Use goes one way: bigger systems use smaller ones, and two systems never depend on each other.
5. A system that several others need stands on its own.
6. Reading a system's description and entry point is enough to use it; open its inside only to change it.
7. Describe each system in `system/`: its folder, job, entry point and who uses it.
8. Change existing parts only where they connect to the new system. Reorganise old work only when a step says so.

## Definition of Done (each step)

- The step's "done when" check is met.
- Changed behaviour has tests where the project can test it; the checks in operations.md pass.
- No unrelated changes, secrets or debug leftovers.
- `system/` docs updated if behaviour, structure, data or commands changed.
- The item's plan ticked and `work/TRACKER.md` updated.
- The user told what to check by hand.

A work item is done when every acceptance criterion is checked and the user signs off.
