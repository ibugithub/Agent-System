"""How much of the Claude usage limits each prompt took (reads local chat records).

Run from a project's root folder:
  python ~/.claude/token-report/token_report.py           most expensive prompts
  python ~/.claude/token-report/token_report.py --hook    Stop hook: report the
                                                          last prompt (JSON on stdin)
  python ~/.claude/token-report/token_report.py --calibrate 5h 34 2h30m
  python ~/.claude/token-report/token_report.py --calibrate 7d 12 4d6h
      Give the used percentage Claude shows now and the time until it resets.

The hook writes one file per day, <project>/.token-report/YYYY-MM-DD.md (ignored
by git): the day's total, then full details of every prompt, newest first.

Limit percentages are ESTIMATES. Each call is weighted by its API price, and the
calibration says how much of that weight equals 100% of a limit. Anthropic does
not publish how the limits are counted.
"""
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()).resolve()
FOLDER = ROOT / ".token-report"
PROJECTS = Path.home() / ".claude" / "projects"
LIMITS = Path(__file__).with_name("limits.json")  # written by --calibrate
WINDOWS = {"5h": ("5-hour", timedelta(hours=5)), "7d": ("7-day", timedelta(days=7))}
UNTRACED = "not traced to a cause (+ or - estimate error)"

IMAGE_TOKENS = 1500  # rough size of one image returned by a tool
# US dollars per million tokens, from
# https://platform.claude.com/docs/en/about-claude/pricing (checked 2026-11-28).
# model: (input, 5-minute cache write, 1-hour cache write, cache read, output)
PRICES = {
    "claude-fable-5-2": (8, 10, 16, 0.20, 40),
    "claude-fable-5-1": (10, 12.5, 20, 0.25, 50),
    "claude-fable-5": (10, 12.5, 20, 1, 50),
    "claude-opus-5-5": (4, 5, 8, 0.20, 20),
    "claude-opus-5": (5, 6.25, 10, 0.50, 25),
    "claude-sonnet-5-5": (2, 2.5, 4, 0.10, 10),
    "claude-sonnet-5": (2, 2.5, 4, 0.20, 10),
    "claude-haiku-5-5": (0.10, 0.125, 0.20, 0.01, 0.50),
    "claude-haiku-4-5": (1, 1.25, 2, 0.10, 5),
}
HAIKU_LONG = (0.50, 0.625, 1, 0.05, 2.50)  # Haiku 5.5, prompts over 100k tokens
FAST_MULTIPLIER = 2
SEARCH_PRICE = 0.01  # per web search
KINDS = ("input", "write5m", "write1h", "read", "output")
SHELL = {"Bash", "PowerShell"}
FILE_IN_COMMAND = re.compile(r"[\w./\\-]+\.(?:md|py|tsx?|jsx?|json|css|html)\b")


def estimate(text):
    """About 4 ASCII characters per token; other scripts (Bangla) cost more."""
    ascii_chars = sum(1 for c in text if c < "\x80")
    return round(ascii_chars / 4 + (len(text) - ascii_chars) / 1.5)


def text_of(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(b.get("text", "") for b in content if isinstance(b, dict))
    return ""


def records(path):
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue  # a line still being written


def short(path_text):
    path_text = path_text.replace("\\", "/")
    root = ROOT.as_posix() + "/"
    if path_text.lower().startswith(root.lower()):
        return path_text[len(root):]
    return Path(path_text).name  # outside the project: name only


def prompt_text(item):
    """The text of a record that starts a new prompt, else None."""
    if item.get("type") != "user" or any(
            item.get(flag) for flag in ("isMeta", "isSidechain", "isCompactSummary")):
        return None
    content = (item.get("message") or {}).get("content")
    if isinstance(content, list) and any(b.get("type") == "tool_result" for b in content):
        return None
    words = re.sub(r"<([\w-]+)[^>]*>.*?</\1>", " ", text_of(content), flags=re.S)
    return " ".join(words.split()) or "(no text)"


def turns(path):
    """Split a chat into prompts: [(prompt, start time, records)]."""
    result = []
    for item in records(path):
        text = prompt_text(item)
        if text is not None:
            result.append((text, item.get("timestamp", ""), []))
        if result:
            result[-1][2].append(item)
    return result


def describe(name, args):
    if name == "Read":
        return f"read {short(args.get('file_path', '?'))}"
    if name in ("Edit", "Write"):
        return f"{name.lower()} {short(args.get('file_path', '?'))}"
    if name in SHELL:
        found = sorted({Path(f).name for f in
                        FILE_IN_COMMAND.findall(str(args.get("command", "")))})
        what = ", ".join(found) or args.get("description") or str(args.get("command", ""))[:60]
        return f"command: {what}"
    if name in ("Grep", "Glob"):
        where = short(args["path"]) if args.get("path") else "project"
        return f"search `{str(args.get('pattern', ''))[:40]}` in {where}"
    return f"tool {name}"


def parse(items):
    """Return (usage by message id, [(action, tokens, cost units)])."""
    usage, calls, events = {}, {}, []
    order = []  # message ids in the order of the model calls
    for item in items:
        if item.get("type") == "system" and item.get("subtype") == "compact_boundary":
            order.append(None)
        message = item.get("message")
        if not isinstance(message, dict):
            continue
        content = message.get("content")
        blocks = content if isinstance(content, list) else []
        if item.get("type") == "assistant":
            raw, key = message.get("usage"), message.get("id")
            if raw and key:
                write = raw.get("cache_creation_input_tokens", 0)
                write1h = (raw.get("cache_creation") or {}).get("ephemeral_1h_input_tokens", 0)
                new = {
                    "input": raw.get("input_tokens", 0),
                    "write1h": write1h,
                    "write5m": write - write1h,
                    "read": raw.get("cache_read_input_tokens", 0),
                    "output": raw.get("output_tokens", 0),
                    "searches": (raw.get("server_tool_use") or {}).get("web_search_requests", 0),
                }
                if key not in usage:
                    order.append(key)
                    usage[key] = new
                else:  # one record per content block; keep the largest values
                    new = {k: max(v, usage[key][k]) for k, v in new.items()}
                    usage[key] = new
                new["model"] = message.get("model", "")
                new["fast"] = raw.get("speed") == "fast"
            for block in blocks:
                if block.get("type") == "tool_use":
                    calls[block["id"]] = (block.get("name"), block.get("input") or {}, len(order))
        elif item.get("type") == "user":
            for block in blocks:
                if block.get("type") != "tool_result":
                    continue
                call = calls.pop(block.get("tool_use_id"), None)
                if not call:
                    continue
                name, args, position = call
                result = block.get("content")
                images = (sum(1 for b in result if isinstance(b, dict) and b.get("type") == "image")
                          if isinstance(result, list) else 0)
                returned = estimate(text_of(result)) + images * IMAGE_TOKENS
                written = 0
                if name in ("Edit", "Write"):
                    written = estimate("".join(
                        str(args.get(k, "")) for k in ("old_string", "new_string", "content")))
                events.append((describe(name, args), returned, written, position))

    actions = []
    for action, returned, written, position in events:
        maker = rates(usage[order[position - 1]])  # the call that used the tool
        tokens = returned + written
        usd = written * maker["output"]
        later = 0
        for key in order[position:]:
            if key is None:  # the chat was summarized here
                break
            # Text stays in the chat: cached once, then re-read by every later call.
            rate = rates(usage[key])
            usd += tokens * (rate["write1h"] if not later else rate["read"])
            later += 1
        actions.append((action, tokens, usd, written * maker["output"]))
    return usage, actions


def rates(call):
    """Dollars per single token of each kind, for the model of one call."""
    model = call["model"]
    # Longest name first, so "claude-opus-5-5" is not priced as "claude-opus-5".
    name = next((n for n in sorted(PRICES, key=len, reverse=True) if model.startswith(n)), None)
    price = PRICES.get(name, (0, 0, 0, 0, 0))
    prompt_size = sum(call[kind] for kind in KINDS[:-1])
    if name == "claude-haiku-5-5" and prompt_size > 100_000:
        price = HAIKU_LONG
    speed = FAST_MULTIPLIER if call["fast"] else 1
    return {kind: value * speed / 1_000_000 for kind, value in zip(KINDS, price)}


def priced(model):
    return any(model.startswith(name) for name in PRICES)


def cost(call):
    """API-equivalent dollars of one model call."""
    rate = rates(call)
    return sum(call[kind] * rate[kind] for kind in KINDS) + call["searches"] * SEARCH_PRICE


def measure(chat, start, items, end=None):
    """Everything one prompt used, including helper agents it started."""
    usage, actions = parse(items)
    helpers = {}
    for sub in chat.with_suffix("").glob("subagents/**/*.jsonl"):
        part = [r for r in records(sub)
                if start <= r.get("timestamp", "") and (not end or r.get("timestamp", "") < end)]
        helpers.update(parse(part)[0])
    every = {**usage, **helpers}
    total = {key: sum(u[key] for u in every.values()) for key in KINDS}
    return {"chat": chat, "calls": every, "main": list(usage.values()),
            "helpers": list(helpers.values()), "total": total, "actions": actions,
            "usd": sum(cost(u) for u in every.values())}


def instruction_files(chat):
    """Files Claude Code loads by itself: instructions, their @imports, memory."""
    queue = [ROOT / "CLAUDE.md", ROOT / "CLAUDE.local.md",
             Path.home() / ".claude" / "CLAUDE.md", chat.parent / "memory" / "MEMORY.md"]
    found = {}
    while queue:
        path = queue.pop(0)
        if path in found or not path.is_file():
            continue
        text = found[path] = path.read_text(encoding="utf-8", errors="replace")
        queue += [path.parent / name for name in re.findall(r"^@(\S+)", text, flags=re.M)]
    return [(short(str(path)), estimate(text)) for path, text in found.items()]


def causes(data):
    """[(cause, tokens or None, dollars)] that together equal the total cost."""
    rows = defaultdict(lambda: [0, 0])
    for action, tokens, usd, _ in data["actions"]:
        rows[action][0] += tokens
        rows[action][1] += usd
    result = [(action, tokens, usd) for action, (tokens, usd) in rows.items()]

    main = data["main"]
    if main:
        # What the first call carried was there before any work; later calls re-read it.
        first = main[0]
        size = sum(first[kind] for kind in KINDS[:-1])
        before = cost({**first, "output": 0, "searches": 0})
        before += sum(size * rates(call)["read"] for call in main[1:])
        left = before
        for name, tokens in instruction_files(data["chat"]):
            usd = before * tokens / size if size else 0
            result.append((f"auto-loaded {name}", tokens, usd))
            left -= usd
        result.append(("earlier chat, system prompt, tools, your message", None, left))
        output = sum(u["output"] * rates(u)["output"] for u in main)
        output -= sum(action[3] for action in data["actions"])  # already in file rows
        result.append(("replies, thinking, commands written by the model", None, max(output, 0)))
        searches = sum(u["searches"] for u in main)
        if searches:
            result.append((f"web searches ({searches})", None, searches * SEARCH_PRICE))
    if data["helpers"]:
        result.append(("helper agents", None, sum(cost(u) for u in data["helpers"])))
    rest = data["usd"] - sum(usd for _, _, usd in result)
    result.append((UNTRACED, None, rest))
    return sorted(result, key=lambda r: r[2], reverse=True)


def limits():
    """{window: weight that equals 100% of that limit}, from the calibrations."""
    if not LIMITS.exists():
        return {}
    return json.loads(LIMITS.read_text(encoding="utf-8"))


def percent(value):
    if value >= 1:
        return f"{value:.1f}%"
    if value >= 0.001:
        return f"{value:.2g}%" if value >= 0.01 else f"{value:.3f}%"
    return "under 0.001%"


def usage_line(weight):
    """'5-hour: ~0.8% · 7-day: ~0.013%' for one prompt's weight."""
    known = limits()
    parts = []
    for window, (label, _) in WINDOWS.items():
        full = known.get(window)
        parts.append(f"{label}: ~{percent(100 * weight / full)}" if full
                     else f"{label}: not calibrated")
    return " · ".join(parts)


def k(number):
    if number >= 1_000_000:
        return f"{number / 1_000_000:.1f}M"
    return f"{number / 1000:.1f}k" if number >= 1000 else str(round(number))


def prompt_report(prompt, data):
    spent = data["usd"] or 1
    models = sorted({u["model"] for u in data["calls"].values() if u["output"]})
    lines = [
        f"**{prompt if len(prompt) <= 70 else prompt[:70] + '…'}**",
        "",
        f"**Total: {usage_line(data['usd'])}**",
        "",
        f"{k(sum(data['total'].values()))} tokens · {len(data['calls'])} model calls · "
        + ", ".join(m.removeprefix("claude-") for m in models),
    ]
    unknown = [m for m in models if not priced(m)]
    if unknown:
        lines += ["", f"⚠️ {', '.join(unknown)} is not in the price list, so not counted."]
    lines += ["", "| What cost it | Tokens | Share of this prompt |", "|---|--:|--:|"]
    for name, tokens, usd in causes(data):
        size = "" if tokens is None else k(tokens)
        lines.append(f"| {name.replace('|', '/')} | {size} | {usd / spent:.1%} |")
    return "\n".join(lines)


def prompts(folder, changed_since=0):
    """Every prompt of a project's chats as (start, text, data), oldest first."""
    seen = set()
    for chat in sorted(folder.glob("*.jsonl"), key=lambda p: p.stat().st_mtime):
        if chat.stat().st_mtime < changed_since:
            continue
        found = turns(chat)
        for index, (prompt, start, items) in enumerate(found):
            end = found[index + 1][1] if index + 1 < len(found) else None
            data = measure(chat, start, items, end)
            if not data["calls"] or set(data["calls"]) <= seen:  # copied from another chat
                continue
            seen.update(data["calls"])
            yield start, prompt, data


def local_time(stamp):
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone()


def day_report(day, rows):
    """The file for one day; `rows` are that day's prompts, newest first."""
    full = limits()

    def share(window, weight):
        return f"~{percent(100 * weight / full[window])}" if window in full else "not calibrated"

    tokens = sum(sum(data["total"].values()) for _, _, data in rows)
    lines = [
        f"**Day total: 7-day: {share('7d', sum(data['usd'] for _, _, data in rows))}**",
        "",
        f"{len(rows)} prompts · {k(tokens)} tokens",
    ]
    for start, prompt, data in rows:
        lines += ["", "---", "", f"## {local_time(start):%d %b, %H:%M}", "",
                  prompt_report(prompt, data)]
    return "\n".join(lines) + "\n"


def report_hook():
    data = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    chat = Path(data["transcript_path"])
    found = turns(chat)
    if not found:
        return
    day = local_time(found[-1][1]).date()
    midnight = datetime.combine(day, datetime.min.time()).timestamp()
    rows = [row for row in prompts(chat.parent, midnight) if local_time(row[0]).date() == day]
    if not rows:
        return
    rows.sort(key=lambda row: row[0], reverse=True)
    FOLDER.mkdir(exist_ok=True)
    ignore = FOLDER / ".gitignore"
    if not ignore.exists():
        ignore.write_text("*" + chr(10), encoding="utf-8")  # keeps the reports out of git
    readme = FOLDER / "README.md"
    if not readme.exists():
        lines = [
            "# Token reports",
            "",
            "One file per day (`YYYY-MM-DD.md`): how much of the Claude limits each prompt took.",
            "",
            f"- Script that writes these files: `{Path(__file__).resolve()}`",
            f"- Calibration values: `{LIMITS.resolve()}`",
            f"- Hook that runs it: `{Path.home() / '.claude' / 'settings.json'}`",
        ]
        readme.write_text(chr(10).join(lines) + chr(10), encoding="utf-8")
    report = FOLDER / f"{day}.md"
    report.write_text(day_report(day, rows), encoding="utf-8")
    print(json.dumps({"systemMessage":
                      f"This prompt: {usage_line(rows[0][2]['usd'])}. "
                      f"Details: .token-report/{report.name}"}))


def report_top(limit=20):
    name = re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
    folders = [d for d in PROJECTS.iterdir() if d.name.lower() == name.lower()]
    if not folders:
        sys.exit(f"No chat records found in {PROJECTS / name}")
    rows = [(data["usd"], start[:10], len(data["calls"]), prompt[:70])
            for start, prompt, data in prompts(folders[0])]
    known = limits()
    window = "7d" if "7d" in known else "5h"
    # Without a calibration, show each prompt's share of all prompts listed here.
    full = known.get(window) or sum(r[0] for r in rows)
    label = f"of {WINDOWS[window][0]}" if known.get(window) else "of project (not calibrated)"
    print(f"{len(rows)} prompts · share {label}\n")
    print("date         share  calls  prompt")
    for weight, day, count, prompt in sorted(rows, reverse=True)[:limit]:
        print(f"{day}  {percent(100 * weight / full):>6}  {count:>5}  {prompt}")


def seconds_until(text):
    """'4d6h', '2h30m' or '45m' as a time span."""
    match = re.fullmatch(r"(?:(\d+)d)?(?:(\d+)h)?(?:(\d+)m)?", text)
    if not match or not any(match.groups()):
        sys.exit(f"Write the time until reset like 4d6h, 2h30m or 45m, not '{text}'.")
    days, hours, minutes = (int(g or 0) for g in match.groups())
    return timedelta(days=days, hours=hours, minutes=minutes)


def calibrate(window, used_text, remaining_text):
    if window not in WINDOWS:
        sys.exit("The window is 5h or 7d.")
    used = float(used_text.rstrip("%"))
    label, length = WINDOWS[window]
    remaining = seconds_until(remaining_text)
    if not 0 < used <= 100 or remaining > length:
        sys.exit(f"The percentage must be 1-100 and the {label} reset within {label}.")
    since = (datetime.now(timezone.utc) + remaining - length).strftime("%Y-%m-%dT%H:%M:%S")
    calls = {}  # by message id, so copied chats count once
    for path in PROJECTS.glob("**/*.jsonl"):
        items = [r for r in records(path) if r.get("timestamp", "") >= since]
        calls.update(parse(items)[0])
    spent = sum(map(cost, calls.values()))
    if not spent:
        sys.exit("No usage is recorded on this computer in that window.")
    known = limits()
    old = known.get(window)
    known[window] = spent / (used / 100)
    LIMITS.write_text(json.dumps(known, indent=2) + "\n", encoding="utf-8")
    print(f"{label} calibrated from {len(calls)} model calls since the window started.")
    if old:
        print(f"1% is now worth {known[window] / old:.2f} times the previous calibration.")
    if used < 10:
        print("Under 10% used, so this is rough. Calibrate again when it is higher.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:] == ["--hook"]:
        report_hook()
    elif len(sys.argv) == 5 and sys.argv[1] == "--calibrate":
        calibrate(*sys.argv[2:])
    elif not sys.argv[1:]:
        report_top()
    else:
        sys.exit(__doc__)
