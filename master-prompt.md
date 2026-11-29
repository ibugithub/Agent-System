# Master prompt: set up my agent system

Copy everything below the line into a new chat, opened in the project's folder.

---

Set up my agent system in this project. It lives at https://github.com/ibugithub/Agent-System and gives a project `AGENTS.md`, `CLAUDE.md`, `system/` (how the project works today) and `work/` (tracker and work items).

Follow these steps in order.

## 1. Get the templates

Clone the repository into a temporary folder **outside** this project:

`git clone --depth 1 https://github.com/ibugithub/Agent-System.git <temporary folder>`

Use the files from the clone. Do not rebuild them from memory or from a summarised web page. If cloning fails, ask me to download https://github.com/ibugithub/Agent-System/archive/refs/heads/main.zip, unzip it outside this project and give you the folder path. If `template/` is missing, stop and tell me. Read the version at the top of `CHANGELOG.md`.

## 2. Find which case this is

This works for any kind of project: any language or tool, with or without code, new or old.

| Case | Sign | What to do |
|---|---|---|
| New project | empty or almost empty folder | steps 3–7 |
| Existing project | files, but no agent system | steps 3–7, documenting the project as it is |
| Own rules or docs already | instruction files, a docs folder, a tracker, or a `system/` or `work/` folder used for something else | steps 3–7; propose how to merge or rename |
| Partly set up | some of this system, but no `agent-system:shared` block | steps 3–7; add what is missing and keep what is there |
| Upgrade | `AGENTS.md` has an `agent-system:shared` block | section 8 only |

If none fits (for example several projects in one folder), explain what you see and ask me.

## 3. Look at the project (read only)

Find what the project is, its tools, folders, commands, checks, environment variable **names** (never print values), which data or services it touches, and any existing instruction or documentation files. Read enough to describe the project truthfully, not every file.

## 4. Ask me

Ask short multiple-choice questions with a recommended option, only for what the project does not show. At least:

1. Who does Git work: me (recommended) or you?
2. If there is a user interface: may you open it to check changes, or do I test it myself (recommended)?
3. Is any data or service live, and what needs my approval before changing it?
4. Which AI tools and models do I use here?
5. New project only: what are we making, for whom, and with which tools?

## 5. Show the plan and wait

List every file you will create, and every existing file you would change, merge or replace. **Change nothing until I say yes.** Never overwrite an existing file without showing me what would be lost.

## 6. Create the files

- Copy `template/` into the project root, keeping the folder layout. Copy with a file command; do not retype files. Then edit only what needs filling.
- Follow each `<!-- setup: ... -->` comment, then delete it. Keep the `agent-system:shared` markers.
- In `work/TRACKER.md`, fill the model table with the models I named.
- Fill every `{{...}}` placeholder from what you saw and what I answered. Delete rows or lines that do not apply. Never invent facts: write "Unknown; to confirm" instead.
- Copy the shared block of `AGENTS.md` **word for word**, with its version.
- Write one file in `system/features/` per real feature, from `work/templates/feature.md`, and add each to the map in `system/README.md`. Add `system/data-model.md` if the project stores structured data. If there are no features yet, remove the feature row from the map. If a template file does not apply, leave it out and remove its links.
- Create `CLAUDE.md` only if I use Claude.
- Put problems you noticed into *Found issues* in the tracker. Do not fix them, and do not change the project’s own files.

## 7. Check and report

- No `{{` and no `<!-- setup:` is left; every link points to a file that exists; the commands in `system/operations.md` match the project.
- Delete the temporary clone you created. Leave a folder I downloaded.
- Tell me what you created, what you were unsure about, and what to check. Do not commit unless I ask.
- Suggest the first tracker item.

## 8. Upgrade an existing agent system

1. Compare the version in the project's shared block with `CHANGELOG.md`. If equal, say so and stop.
2. Show me the changes since that version and which files they affect. Wait for yes.
3. Replace only the text between the `agent-system:shared` markers in `AGENTS.md`. If someone edited that text in this project, show the difference and ask.
4. Add new templates or sections from the changelog without removing project content. Never replace the tracker, work items or `system/` documents; reshape or remove content in them only where the changelog says so, after showing me what changes and getting my yes.
5. Report as in step 7.
