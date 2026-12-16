"""Requirements linter: checks every FR and NFR against the ISO/IEC/IEEE 29148 characteristics
(necessary, unambiguous, complete, singular, feasible, verifiable) as far as they can be checked
mechanically, plus ISO/IEC 25010:2023 classification. Feasibility cannot be checked by a program:
it comes from review notes (`review_note` / `feasible: false`) recorded in requirements.yml.

Usage:  python tools/req_lint.py        (exit code 1 if any check fails)
"""
from __future__ import annotations

import re
import sys

from doclib import ISO25010_2023, load_requirements

VAGUE = [
    "fast", "quick", "quickly", "easy", "easily", "user-friendly", "user friendly", "simple", "simply",
    "efficient", "efficiently", "flexible", "robust", "appropriate", "adequate", "sufficient", "reasonable",
    "etc", "several", "various", "normally", "usually", "generally", "approximately", "as appropriate",
    "as needed", "if possible", "where possible", "tbd", "tbc", "and/or", "e.g", "i.e", "should", "may",
    "might", "could", "minimal", "optimal", "seamless", "intuitive", "modern", "best", "nice",
]
VAGUE_RE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(v) for v in VAGUE) + r")(?![\w-])", re.IGNORECASE)
OBSERVABLE_RE = re.compile(r"\d|'|\b(shows?|refused|rejected|appears?|returns?|contains?|becomes?|gives?|changes?|"
                           r"works?|offered|created|creates|disabled|equal|lists?|redirects?|receives?|cannot|"
                           r"moves?|adds?|raises?|hides?|shown|drops?)\b", re.IGNORECASE)
# Two or more of these actions in one statement usually means two behaviours (e.g. "create, edit and deactivate").
ACTIONS = ("create", "edit", "delete", "deactivate", "reactivate", "change", "remove", "add", "update", "rename",
           "view", "cancel", "hide", "show", "list", "recalculate", "mark", "merge")
# Only words in verb position count: after "shall", "to", "and", "or" or a comma ("each status change" is a noun).
ACTION_RE = re.compile(r"(?:\bshall|\bto|\band|\bor|,)\s+(" + "|".join(ACTIONS) + r")\b", re.IGNORECASE)
CHARS = ("necessary", "unambiguous", "complete", "singular", "feasible", "verifiable")


def _res(ok: bool = True, note: str = "") -> dict:
    return {"ok": ok, "note": note}


def _ids_exist(text: str, known: set[str]) -> list[str]:
    return [ref for ref in re.findall(r"\b(?:BR|FR|NFR|DC|UC|AS)\d+\b", text) if ref not in known]


def validate_all(req: dict) -> dict[str, dict]:
    known = {x["id"] for key in ("functional", "nonfunctional", "constraints", "use_cases", "business_rules", "assumptions")
             for x in req[key]}
    features = {f["id"] for f in req["features"]}
    used_in_uc: dict[str, list[str]] = {}
    for uc in req["use_cases"]:
        for fr in uc["frs"]:
            used_in_uc.setdefault(fr, []).append(uc["id"])

    results: dict[str, dict] = {}
    for fr in req["functional"]:
        text = fr.get("text", "")
        acc = fr.get("acceptance", "")
        r = {c: _res() for c in CHARS}
        # necessary: traces to a feature and is realised by at least one use case
        if fr.get("feature") not in features or fr["id"] not in used_in_uc:
            r["necessary"] = _res(False, "not traced to a feature and a use case")
        # unambiguous: no vague or weak words in the requirement statement
        vague = sorted({m.group(1).lower() for m in VAGUE_RE.finditer(text)})
        if vague:
            r["unambiguous"] = _res(False, "vague word(s): " + ", ".join(vague))
        # complete: all attributes present, no open items, all referenced IDs exist
        missing = [k for k in ("text", "priority", "acceptance", "verification", "feature") if not fr.get(k)]
        dangling = _ids_exist(text + " " + acc, known)
        if missing or dangling or re.search(r"\b(TBD|TBC|TODO)\b", text + acc):
            r["complete"] = _res(False, ("missing " + ", ".join(missing) + " " if missing else "")
                                 + ("unknown reference(s) " + ", ".join(dangling) if dangling else ""))
        # singular: exactly one 'shall', one sentence, no 'and/or'
        shalls = len(re.findall(r"\bshall\b", text))
        sentences = len(re.findall(r"[.!?](\s|$)", text))
        actions = sorted({a.lower() for a in ACTION_RE.findall(text)})
        if shalls != 1 or sentences > 1 or "and/or" in text:
            r["singular"] = _res(False, f"{shalls} 'shall', {sentences} sentence(s)")
        elif len(actions) > 1 and not fr.get("singular_ok"):
            r["singular"] = _res(False, "several actions: " + ", ".join(actions))
        elif fr.get("singular_note"):
            r["singular"] = _res(True, fr["singular_note"])
        if fr.get("singular_partial"):
            r["singular"]["partial"] = True
        # feasible: only a reviewer can decide; honour explicit review flags
        if fr.get("feasible") is False:
            r["feasible"] = _res(False, fr.get("review_note", "flagged in review"))
        elif fr.get("review_note"):
            r["feasible"] = _res(True, fr["review_note"])
        # verifiable: method given and an observable acceptance criterion
        if fr.get("verification") not in req["verification_methods"] or not acc or not OBSERVABLE_RE.search(acc):
            r["verifiable"] = _res(False, "no verification method or no observable acceptance criterion")
        elif fr["verification"] == "I":
            r["verifiable"] = _res(True, "verified by inspection")
        results[fr["id"]] = r

    for n in req["nonfunctional"]:
        text = n.get("text", "")
        r = {c: _res() for c in CHARS}
        char, sub = n.get("characteristic"), n.get("sub")
        if char not in ISO25010_2023:
            r["necessary"] = _res(False, f"'{char}' is not an ISO/IEC 25010:2023 characteristic")
        elif sub not in ISO25010_2023[char]:
            r["complete"] = _res(False, f"'{sub}' is not a sub-characteristic of {char}")
        vague = sorted({m.group(1).lower() for m in VAGUE_RE.finditer(text)})
        if vague:
            r["unambiguous"] = _res(False, "vague word(s): " + ", ".join(vague))
        missing = [k for k in ("text", "priority", "target", "measurement") if not n.get(k)]
        dangling = _ids_exist(text, known)
        if missing or dangling:
            r["complete"] = _res(False, ("missing " + ", ".join(missing) + " " if missing else "")
                                 + ("unknown reference(s) " + ", ".join(dangling) if dangling else ""))
        shalls = len(re.findall(r"\bshall\b", text))
        sentences = len(re.findall(r"[.!?](\s|$)", text))
        if shalls != 1 or sentences > 1:
            r["singular"] = _res(False, f"{shalls} 'shall', {sentences} sentence(s)")
        if n.get("feasible") is False:
            r["feasible"] = _res(False, n.get("review_note", "flagged in review"))
        elif n.get("review_note"):
            r["feasible"] = _res(True, n["review_note"])
        if not re.search(r"\d", n.get("target", "")) or not n.get("measurement"):
            r["verifiable"] = _res(False, "target has no number or no measurement method")
        results[n["id"]] = r
    return results


def structural_errors(req: dict) -> list[str]:
    errors = []
    for key, prefix in (("functional", "FR"), ("nonfunctional", "NFR"), ("constraints", "DC"),
                        ("use_cases", "UC"), ("business_rules", "BR"), ("assumptions", "AS")):
        ids = [x["id"] for x in req[key]]
        expected = [f"{prefix}{i}" for i in range(1, len(ids) + 1)]
        if ids != expected:
            errors.append(f"{key}: IDs must be {prefix}1..{prefix}{len(ids)} in order, found {ids}")
    for k in ("functional", "nonfunctional"):
        for x in req[k]:
            if x.get("priority") not in req["priorities"]:
                errors.append(f"{x['id']}: unknown priority {x.get('priority')}")
    return errors


def main() -> int:
    req = load_requirements()
    errors = structural_errors(req)
    results = validate_all(req)
    failures = [(rid, c, res[c]["note"]) for rid, res in results.items() for c in CHARS if not res[c]["ok"]]
    for e in errors:
        print("ERROR", e)
    for rid, c, note in failures:
        print(f"FAIL  {rid:6} {c:12} {note}")
    print(f"req_lint: {len(results)} requirements checked "
          f"({len(req['functional'])} FR, {len(req['nonfunctional'])} NFR); "
          f"{len(failures)} characteristic failure(s), {len(errors)} structural error(s)")
    return 1 if failures or errors else 0


if __name__ == "__main__":
    sys.exit(main())
