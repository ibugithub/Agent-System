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
11. **Solve the kind, not the case.** Before adding a check or a special case for one value (one key, one file, one word), ask: is this value one example of a bigger kind? If yes, write one rule for the whole kind (example: one list of allowed keys, not one check per wrong key). If a rule for that kind already exists, extend it instead of writing a new one.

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

## Tests

<!-- setup: leave out this section if the project has nothing to test automatically -->

Follow the industry standard:

- **Test pyramid:** many small tests, few large ones.
- **FIRST:** fast, independent of each other, repeatable (any computer, date or order), self-checking, written together with the code.
- **Test behaviour, not how it is built.** Replace (mock) only what is outside the project's control.
- **One reason to fail:** a test checks one behaviour, and its name says which.
- **Coverage is a hint, never a goal.**
- **Content is validated where it enters, not tested.**

Before adding a test, answer all five. If one answer is wrong, don't add it:

1. **What does it catch?** Name one realistic mistake in the code.
2. **Is it caught already** by a test or checker? Search first. If nearly, extend that one.
3. **Is there a smaller way?** One more case in an existing test, made-up data, a lower level.
4. **Does it stay right when the content changes?** It must fail only because the code is wrong.
5. **Is it one of many?** If the test checks one value and the same mistake can happen with many other values, test the general rule once with a made-up value. A test you would need to copy for every new value is the wrong test, and the code under it is usually wrong too ("Solve the kind, not the case").

- Made-up data only; never live data, real accounts or the network. A guard in the test settings makes a test fail that tries, also when the code swallows the error.
- Data that no test changes is prepared once per class or file. A test of a failure halfway keeps its own full, clean start.
- Never remove a test because it is slow. Remove one only when its code is gone, or another test or checker catches the same mistakes and the user agrees.
- At the end of a step, list every new test with the mistake it catches. The user may have any of them taken out before the step counts as done.

### Running tests

- **Two runs** (commands in operations.md). Quick, while building: the small tests and those of the changed part. It says what it left out and never counts as proof. Full: every test, at the end of every step.
- **Green only when the run says so itself:** its last line says it passed and how many tests ran. No tests, a stopped process, an unexpected success or a crash is red. Fewer tests than last time needs a reason.
- **Time limits** for quick and full are written in operations.md. Look at speed only when one is passed.
- **After a change to shared test data**, plant the same few faults before and after, and compare which tests fail, test by test. "Still green" does not show that the tests still catch mistakes.
- **A saved, prepared test database** (if used) has a key of everything it depends on, and one test compares it with a fresh one. An outdated copy hides broken migrations.

## Definition of Done (each step)

- The step's "done when" check is met.
- Changed behaviour has tests (new or existing) where the project can test it; the checks in operations.md pass.
- No unrelated changes, secrets or debug leftovers.
- `system/` docs updated if behaviour, structure, data or commands changed.
- The item's plan ticked and `work/TRACKER.md` updated.
- The user told what to check by hand.

A work item is done when every acceptance criterion is checked and the user signs off.
