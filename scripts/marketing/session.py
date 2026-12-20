#!/usr/bin/env python3
"""Print a coloured Python REPL session for the marketing images.

Every line is really run against pyroj; render.py turns the colours into
HTML. Usage: python3 scripts/marketing/session.py quick-start|formats
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

PROMPT, CODE, OUT, NOTE, RESET = "\x1b[33m", "\x1b[1m", "\x1b[32m", "\x1b[90m", "\x1b[0m"

SESSIONS = {
    "quick-start": [
        "from datetime import date",
        "from pyroj import KurdishDate",
        "",
        "# 17 December 2026",
        "today = KurdishDate.from_gregorian(date(2026, 12, 17))",
        "today",
        "today.to_persian(), today.to_islamic()",
        "",
        "# Newroz: the Kurdish new year",
        "KurdishDate(2727, 1, 1).to_gregorian()",
    ],
    "formats": [
        "from pyroj import CalendarKind, format_calendar_date",
        "",
        'fmt = "%A %-d %B %Y"',
        'format_calendar_date(today, fmt, locale="en")',
        'print(format_calendar_date(today, fmt, locale="ckb"))',
        'print(format_calendar_date(today, "%Y-%m-%d", locale="ckb", use_locale_digits=True))',
        "",
        "for cal in CalendarKind:",
        '    print(f"{cal.name:<9}", format_calendar_date(today, fmt, calendar=cal))',
        "",
    ],
}


def main() -> None:
    name = sys.argv[1] if len(sys.argv) > 1 else "quick-start"
    env: dict[str, object] = {}
    if name != "quick-start":  # later sessions continue from the first one
        exec(
            "from datetime import date\nfrom pyroj import KurdishDate\n"
            "today = KurdishDate.from_gregorian(date(2026, 12, 17))",
            env,
        )
    block: list[str] = []
    for line in SESSIONS[name]:
        if line.startswith("    "):
            block.append(line)
            print(f"{PROMPT}...{RESET} {CODE}{line}{RESET}")
            continue
        if block:  # run a finished for-loop
            src = "\n".join(block)
            block = []
            exec(compile(src, "<repl>", "exec"), env)
            if not line:
                continue
        if not line:
            print()
        elif line.startswith("#"):
            print(f"{NOTE}{line}{RESET}")
        elif line.endswith(":"):
            block.append(line)
            print(f"{PROMPT}>>>{RESET} {CODE}{line}{RESET}")
        else:
            print(f"{PROMPT}>>>{RESET} {CODE}{line}{RESET}")
            try:
                value = eval(compile(line, "<repl>", "eval"), env)
            except SyntaxError:
                exec(compile(line, "<repl>", "exec"), env)
                continue
            if value is not None:
                print(f"{OUT}{value!r}{RESET}")
                sys.stdout.flush()


if __name__ == "__main__":
    main()
