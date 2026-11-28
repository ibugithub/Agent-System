# Token report (optional, Claude Code only)

Shows what each prompt cost: its estimated share of the 5-hour and 7-day usage limits, and which reads, edits, commands and auto-loaded files caused it.

A local script, run by a Stop hook after each reply. It makes no model calls, so it adds no tokens.

## What you get

In every project, `.token-report/YYYY-MM-DD.md` (ignored by git): the day's 7-day total, then details of every prompt, newest first.

## Install

Needs Python 3.9 or newer.

1. Copy `token_report.py` to `~/.claude/token-report/`.
2. Add this to `~/.claude/settings.json`, merging with any `hooks` you already have. Replace both placeholders with full paths, using forward slashes.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "\"<path to python>\" -I \"<home folder>/.claude/token-report/token_report.py\" --hook",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

3. Start a new chat (reload the editor window if needed), send a prompt and open the day's file.

## Calibrate

Percentages appear only after calibration. Look at your current usage (`/usage` in Claude Code, or the usage settings on claude.ai) and give the used percentage and the time until each limit resets:

```
python ~/.claude/token-report/token_report.py --calibrate 5h 34 2h30m
python ~/.claude/token-report/token_report.py --calibrate 7d 12 4d6h
```

This writes `limits.json` next to the script. Calibrate again now and then; below 10% used it is rough.

## Most expensive prompts

From a project's root folder:

```
python ~/.claude/token-report/token_report.py
```

## Limits of the numbers

- Token counts come from Claude Code's local chat records. Everything else is an estimate.
- Percentages assume a limit rises in line with API price. How limits are counted is not published.
- Usage from other computers or apps is not in the local records, so it distorts calibration.
- Per-file figures come from text length.
- Model prices are written in the script (`PRICES`, with the date checked). Update them for new models or price changes; an unknown model is not counted.
- The record format is internal to Claude Code and may change with an update.
- Tried on Windows with the VS Code extension only.
