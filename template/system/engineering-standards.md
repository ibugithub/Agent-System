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

## Definition of Done (each step)

- The step's "done when" check is met.
- Changed behaviour has tests where the project can test it; the checks in operations.md pass.
- No unrelated changes, secrets or debug leftovers.
- `system/` docs updated if behaviour, structure, data or commands changed.
- The item's plan ticked and `work/TRACKER.md` updated.
- The user told what to check by hand.

A work item is done when every acceptance criterion is checked and the user signs off.
