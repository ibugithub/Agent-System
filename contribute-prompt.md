# Contribute prompt: send improvements back to Agent-System

Copy everything below the line into a chat opened in a project that uses the agent system.

---

Send this project's improvements to my agent system's idea list. The central repository is https://github.com/ibugithub/Agent-System. **It is public.** This task only adds ideas: do not change its templates or version.

## 1. Find the local copy

Ask me for the folder of my local Agent-System clone. If I have none, do steps 2–3 and give me the rows to paste into `IDEAS.md` myself. If I have one, check that it has no uncommitted changes and pull the latest `main` (fast-forward only). If either fails, stop and tell me.

## 2. Collect

- Rows of type **System** under *Found issues* in `work/TRACKER.md` that are not marked as sent.
- Changes made in this project to the `agent-system:shared` block of `AGENTS.md`: compare it with `template/AGENTS.md` of the same version (use the clone's history if the version is older). A difference that only comes from a newer version is not an idea.
- Anything I name in this chat as an improvement to the way of working.

Skip what `IDEAS.md` or `CHANGELOG.md` already covers.

## 3. Clean and show

Rewrite each idea so it makes sense for any project. Remove project, company and person names, paths, code, data and secrets. If an idea only makes sense with those, leave it out and say so.

Show the rows (date, idea, why, status "New") and wait for my yes. Include only the rows I approve.

## 4. Record

- Add the approved rows to `IDEAS.md` in the clone.
- In this project's tracker, add "(sent <date>)" to each row you sent. Change nothing else here.
- Show the change to `IDEAS.md`. Commit and push only that file, and only when I say so. Never force-push.
