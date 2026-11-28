# System documentation

How {{PROJECT_NAME}} works **today**. Read this instead of exploring the project. Open only the file you need.

## Product

{{PRODUCT: what it does and for whom, in two or three sentences}}

| Who | Does |
|---|---|
| {{USER_KIND}} | {{WHAT_THEY_DO}} |

**Not built yet:** {{LIST}}

**Out of scope:** {{LIST}}

## Map

| Question | File |
|---|---|
| Stack, folders, flow, where things live | [architecture.md](architecture.md) |
| {{FEATURE}} | [features/{{feature}}.md](features/) |
| Run, build, check, release, secrets | [operations.md](operations.md) |
| Rules for changes and Definition of Done | [engineering-standards.md](engineering-standards.md) |
| Why it is this way | [decisions.md](decisions.md) |

Planned and ongoing changes are **not** here; they are in [../work/TRACKER.md](../work/TRACKER.md).

**Upkeep:** when a change alters behaviour, structure, data or commands, update the matching file here in the same step. A new feature gets its own file in `features/`, copied from `../work/templates/feature.md`, and a row in the map.

**Size:** keep this map short. Split a file that grows past about 12,000 characters. Never import these files into `AGENTS.md` or `CLAUDE.md`; they are read only when needed.
