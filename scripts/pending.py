#!/usr/bin/env python3
"""Pending-list scan and update-check stamp for a companion kit.

Standalone: Python 3 standard library only, no network, no account.
The kit works without this script; where a tool can run code, the
script makes two bookkeeping jobs mechanical instead of remembered:

  scan   Read a pending list and print what is due, as one line.
  stamp  Record an update check in a profile/state file and roll
         the next due date forward.

Pending list format (one item per line; other lines are ignored):

  - [ ] 2026-12-21 | Ask how the soup turned out | tries: 0
  - [x] 2026-12-14 | Done items stay for the record | tries: 1

`tries` is optional and counts follow-ups already made. An item that
has had two follow-ups rests: scan does not surface it again.
"""
import argparse
import datetime
import os
import re
import sys
import tempfile

ITEM = re.compile(
    r"^- \[(?P<done>[ xX])\] (?P<due>\d{4}-\d{2}-\d{2}) \| "
    r"(?P<text>[^|]+?)(?: \| tries: (?P<tries>\d+))?\s*$"
)
MAX_TRIES = 2


def parse_date(value, what):
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        raise SystemExit(f"refused: {what} is not a YYYY-MM-DD date: {value!r}")


def cmd_scan(args):
    today = parse_date(args.today, "--today") if args.today else datetime.date.today()
    try:
        lines = open(args.file, encoding="utf-8").read().splitlines()
    except OSError as exc:
        raise SystemExit(f"refused: cannot read pending list {args.file}: {exc.strerror}")
    due, malformed = [], []
    for number, line in enumerate(lines, 1):
        if not line.startswith("- ["):
            continue
        match = ITEM.match(line)
        if not match:
            malformed.append(number)
            continue
        if match.group("done").lower() == "x":
            continue
        tries = int(match.group("tries") or 0)
        if tries >= MAX_TRIES:
            continue
        if parse_date(match.group("due"), f"line {number} due date") <= today:
            due.append((match.group("due"), match.group("text").strip()))
    if malformed:
        raise SystemExit(
            "refused: malformed pending item on line(s) "
            + ", ".join(str(n) for n in malformed)
            + " — expected: - [ ] YYYY-MM-DD | text | tries: N"
        )
    due.sort()
    if not due:
        print("PENDING DUE 0")
    else:
        named = "; ".join(f"{text} (due {date})" for date, text in due)
        print(f"PENDING DUE {len(due)}: {named}")
    return 0


def cmd_stamp(args):
    today = parse_date(args.today, "--today") if args.today else datetime.date.today()
    if args.cadence not in ("weekly", "monthly"):
        raise SystemExit(f"refused: --cadence must be weekly or monthly: {args.cadence!r}")
    if args.result not in ("no-update", "update"):
        raise SystemExit(f"refused: --result must be no-update or update: {args.result!r}")
    if not re.fullmatch(r"[0-9][0-9A-Za-z.\-]*", args.version):
        raise SystemExit(f"refused: --version does not look like a version: {args.version!r}")
    try:
        text = open(args.file, encoding="utf-8").read()
    except OSError as exc:
        raise SystemExit(f"refused: cannot read state file {args.file}: {exc.strerror}")
    if args.cadence == "weekly":
        next_due = today + datetime.timedelta(days=7)
    else:
        month = today.month % 12 + 1
        year = today.year + (today.month == 12)
        day = min(today.day, [31, 29 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 28,
                               31, 30, 31, 30, 31, 31, 30, 31, 30, 31][month - 1])
        next_due = datetime.date(year, month, day)
    note = "no update" if args.result == "no-update" else "update found"
    stamp_line = f"Last update check: {today.isoformat()} ({note} — still v{args.version})" \
        if args.result == "no-update" else \
        f"Last update check: {today.isoformat()} (update found — v{args.version} available)"
    due_line = f"Next update check due: {next_due.isoformat()}"
    for prefix, new_line in (("Last update check:", stamp_line),
                             ("Next update check due:", due_line)):
        pattern = re.compile(rf"^{re.escape(prefix)}.*$", re.MULTILINE)
        if pattern.search(text):
            text = pattern.sub(new_line, text, count=1)
        else:
            if "## Kit info" not in text:
                text = text.rstrip("\n") + "\n\n## Kit info\n"
            text = text.rstrip("\n") + "\n" + new_line + "\n"
    folder = os.path.dirname(os.path.abspath(args.file))
    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".stamp-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        os.replace(tmp, args.file)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    print(f"STAMPED {stamp_line} | {due_line}")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="print pending items due today or earlier")
    scan.add_argument("--file", required=True, help="pending list file")
    scan.add_argument("--today", help="override today (YYYY-MM-DD), for testing")
    scan.set_defaults(func=cmd_scan)
    stamp = sub.add_parser("stamp", help="record an update check and roll the due date")
    stamp.add_argument("--file", required=True, help="profile/state file to stamp")
    stamp.add_argument("--version", required=True, help="installed kit version")
    stamp.add_argument("--result", required=True, help="no-update or update")
    stamp.add_argument("--cadence", default="weekly", help="weekly (default) or monthly")
    stamp.add_argument("--today", help="override today (YYYY-MM-DD), for testing")
    stamp.set_defaults(func=cmd_stamp)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
