"""Renumber FR and NFR identifiers to FR1..FRn / NFR1..NFRn in the order they appear in requirements.yml,
and rewrite every reference in the listed files with one simultaneous mapping.

Use only BEFORE a baseline is published (IDs are permanent afterwards). New requirements can be inserted with
temporary IDs such as FR40.1; this script turns them into sequential IDs.

Usage: python tools/renumber.py [--dry-run]
"""
from __future__ import annotations

import re
import sys

from doclib import ROOT, load_requirements

FILES = [
    ROOT / "docs" / "requirements" / "requirements.yml",
    ROOT / "docs" / "sad" / "01-analysis.md",
    ROOT / "docs" / "defense" / "01-analysis-qa.md",
    ROOT / "docs" / "HUMAN_TODO.md",
    *sorted((ROOT / "docs" / "diagrams" / "src").glob("*.puml")),
]
REF = re.compile(r"\b(FR|NFR)(\d+(?:\.\d+)?)\b")


def main() -> int:
    req = load_requirements()
    mapping: dict[str, str] = {}
    for key, prefix in (("functional", "FR"), ("nonfunctional", "NFR")):
        for i, item in enumerate(req[key], 1):
            mapping[str(item["id"])] = f"{prefix}{i}"
    changed = {k: v for k, v in mapping.items() if k != v}
    print(f"{len(changed)} identifier(s) change")
    if "--dry-run" in sys.argv:
        for k, v in changed.items():
            print(f"  {k} -> {v}")
        return 0
    unknown: set[str] = set()

    def repl(m: re.Match) -> str:
        ident = m.group(1) + m.group(2)
        if ident not in mapping:
            unknown.add(ident)
            return ident
        return mapping[ident]

    for path in FILES:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        new = REF.sub(repl, text)
        if new != text:
            path.write_text(new, encoding="utf-8", newline="\n")
            print(f"  updated {path.relative_to(ROOT)}")
    if unknown:
        print("WARNING unknown identifiers left unchanged:", sorted(unknown))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
