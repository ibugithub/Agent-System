# {{PROJECT_NAME}} — Work Tracker

**Last updated:** {{DATE}} · **Next free ID:** W-001  
**Purpose:** only work that is not started or not finished by the assistant. A new chat reads this file first.  
**Waiting for the user's checks:** [WAITING.md](WAITING.md) (read only when a result is reported).  
**Details:** `work/items/<ID>/`. How the project works today: `system/README.md`.

**Legend:** 🟡 in progress · ⬜ not started · 👤 user decision or test needed  
**Types:** FEAT new feature · IMP improve existing · FIX bug  
**Size:** Epic (planned, several steps) · Task (one go) · — not chosen yet

## Current focus

- {{CURRENT_FOCUS: one bullet per active item, with the **Next** step; or "No active item. Next: choose one."}}

## Model and effort

<!-- setup: fill the model column with the models available in this project -->

| Level | Model · effort | Used for |
|---|---|---|
| Design | {{MODEL}} | Large design work |
| Careful | {{MODEL}} | Brief and design; anything risky or hard to undo: security, permissions, stored data, money, key rules |
| Careful, light | {{MODEL}} | Medium-sized steps where one rule must be exactly right |
| Normal | {{MODEL}} | Feature work that follows an agreed pattern |
| Small | {{MODEL}} | Small or mechanical steps |
| Minimal | {{MODEL}} | Text-only and tracker updates |

## A. Items

| ID | Type | Title | Stage | Status | Model · effort | Size |
|---|---|---|---|---|---|---|

## B. Steps of Epics in progress

One table per started Epic, copied in short form from its `plan.md`.

## C. Open work carried over

| Item | What is left | When |
|---|---|---|

## D. Found issues

Noticed while working; not agreed work yet (AGENTS.md A4). Types: Bug, Risk, Improvement, System.

| Date | Type | What | Where | Impact |
|---|---|---|---|---|

## Log

Newest first, last 6 lines, one short sentence each.

| Date | Event |
|---|---|
| {{DATE}} | Agent system set up (version {{VERSION}}). |
