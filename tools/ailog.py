"""AI-use log for both courses (one master CSV, exported in each course's template).

  python tools/ailog.py add --student "Member A" --tool "Claude Code (Claude Opus 5.5)" \
        --prompt "..." --output "..." --decision keep|change|reject|pending --reason "..." \
        --course SAD|SQA|BOTH --artefact "docs/sad/01-analysis.md"
  python tools/ailog.py list
  python tools/ailog.py export --course sad|sqa        (Markdown table in the course template)
  python tools/ailog.py rename "Member A" "Real Name"  (after the group fills in names)

Never put personal data, secrets or tokens in the log.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import sys

from doclib import AILOG_COLUMNS, AILOG_FILE, gen_ailog, load_ailog, load_project

DECISIONS = {"keep", "change", "reject", "pending"}


def write_all(rows: list[dict]) -> None:
    AILOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(AILOG_FILE, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=AILOG_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)


def cmd_add(a: argparse.Namespace) -> int:
    if a.decision not in DECISIONS:
        print(f"decision must be one of {sorted(DECISIONS)}")
        return 1
    rows = load_ailog()
    row = {
        "id": f"LOG-{len(rows) + 1}",
        "date": a.date or dt.date.today().isoformat(),
        "student": a.student or load_project().get("current_driver", ""),
        "tool": a.tool,
        "prompt_short": a.prompt,
        "ai_output": a.output,
        "decision": a.decision,
        "reason": a.reason,
        "course": a.course.upper(),
        "artefact": a.artefact,
    }
    rows.append(row)
    write_all(rows)
    print(f"added {row['id']}")
    return 0


def cmd_list(_a: argparse.Namespace) -> int:
    for r in load_ailog():
        print(f"{r['id']:7} {r['date']} {r['course']:4} {r['decision']:8} {r['prompt_short'][:70]}")
    return 0


def cmd_export(a: argparse.Namespace) -> int:
    print(gen_ailog({}, [a.course]))
    return 0


def cmd_rename(a: argparse.Namespace) -> int:
    rows = load_ailog()
    n = 0
    for r in rows:
        if r["student"] == a.old:
            r["student"] = a.new
            n += 1
    write_all(rows)
    print(f"renamed {n} row(s)")
    return 0


def main() -> int:
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    add = sub.add_parser("add")
    add.add_argument("--date")
    add.add_argument("--student")
    add.add_argument("--tool", required=True)
    add.add_argument("--prompt", required=True)
    add.add_argument("--output", required=True)
    add.add_argument("--decision", required=True)
    add.add_argument("--reason", required=True)
    add.add_argument("--course", required=True)
    add.add_argument("--artefact", required=True)
    add.set_defaults(fn=cmd_add)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    exp = sub.add_parser("export")
    exp.add_argument("--course", default="sad")
    exp.set_defaults(fn=cmd_export)
    ren = sub.add_parser("rename")
    ren.add_argument("old")
    ren.add_argument("new")
    ren.set_defaults(fn=cmd_rename)
    args = p.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
