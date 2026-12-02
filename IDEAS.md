# Ideas

Improvements found in real projects, not yet applied.

| Date | Idea | Why | Status |
|---|---|---|---|
| 2026-12-01 | Two test commands: quick while building (small tests and the changed part), full at the end of a step. Quick says what it left out and never counts as proof | Fast steps without mistaking a partial run for a full one | New |
| 2026-12-01 | A guard in the test settings makes a test fail that opens real content, another computer or another database, also when the code swallows the error | A rule nobody checks is broken by accident | New |
| 2026-12-01 | Data that no test changes is prepared once per class. Tests of failures halfway keep their full, clean start | Most time is preparation; failure tests must not depend on each other | New |
| 2026-12-01 | Before and after a change to shared test data, plant the same faults and compare which tests fail, test by test | "Still green" does not show that the tests still catch mistakes | New |
| 2026-12-01 | A saved, prepared test database needs a key of everything it depends on, and one test that compares it with a fresh one | An outdated copy hides broken migrations | New |
| 2026-12-01 | A run is green only when it says so itself: no tests, a dead process, an unexpected success and a crash are red, and fewer tests than last time are reported | These look like success in many test tools | New |
| 2026-12-01 | Write down a time limit; look at speed again only when it is passed | Speed is kept without an audit in every step | New |
