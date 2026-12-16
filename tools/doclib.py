"""Shared helpers for the documentation tools: loading data and generating Markdown fragments.

Everything a document shows about requirements, use cases or the AI log is generated from
docs/requirements/requirements.yml, PROJECT.yaml and docs/00-meta/ai-log.csv, so the documents,
the validation table and docs/traceability/trace.yml can never disagree.
"""
from __future__ import annotations

import csv
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DESIGN_FILE = ROOT / "docs" / "design" / "design.yml"
REQ_FILE = ROOT / "docs" / "requirements" / "requirements.yml"
PROJECT_FILE = ROOT / "PROJECT.yaml"
AILOG_FILE = ROOT / "docs" / "00-meta" / "ai-log.csv"
DIAGRAM_SRC = ROOT / "docs" / "diagrams" / "src"

PRIORITY_LABEL = {"MUST": "Must", "SHOULD": "Should", "COULD": "Could"}

# ISO/IEC 25010:2023 product quality model: characteristics and sub-characteristics.
ISO25010_2023 = {
    "Functional suitability": ["Functional completeness", "Functional correctness", "Functional appropriateness"],
    "Performance efficiency": ["Time behaviour", "Resource utilization", "Capacity"],
    "Compatibility": ["Co-existence", "Interoperability"],
    "Interaction capability": [
        "Appropriateness recognizability", "Learnability", "Operability", "User error protection",
        "User engagement", "Inclusivity", "User assistance", "Self-descriptiveness",
    ],
    "Reliability": ["Faultlessness", "Availability", "Fault tolerance", "Recoverability"],
    "Security": ["Confidentiality", "Integrity", "Non-repudiation", "Accountability", "Authenticity", "Resistance"],
    "Maintainability": ["Modularity", "Reusability", "Analysability", "Modifiability", "Testability"],
    "Flexibility": ["Adaptability", "Scalability", "Installability", "Replaceability"],
    "Safety": ["Operational constraint", "Risk identification", "Fail safe", "Hazard warning", "Safe integration"],
}

AILOG_COLUMNS = ["id", "date", "student", "tool", "prompt_short", "ai_output", "decision", "reason", "course", "artefact"]


# --------------------------------------------------------------------------- loading
def load_yaml(path: Path) -> dict:
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_project() -> dict:
    return load_yaml(PROJECT_FILE)


def load_requirements() -> dict:
    return load_yaml(REQ_FILE)


def load_design() -> dict:
    return load_yaml(DESIGN_FILE)


def load_ailog() -> list[dict]:
    if not AILOG_FILE.exists():
        return []
    with open(AILOG_FILE, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def project_vars(project: dict) -> dict[str, str]:
    """Flatten PROJECT.yaml into {{placeholder}} values."""
    team = project.get("team", [])
    courses = project.get("courses", {})
    values = {
        "shop_name": project.get("shop_name", ""),
        "shop_tagline": project.get("shop_tagline", ""),
        "current_driver": project.get("current_driver", ""),
        "team_list": ", ".join(team),
        "team_lines": "\n".join(f"- {m}" for m in team),
        "group_size": str(project.get("group_size", "")),
        "sad_code": courses.get("sad", {}).get("code", ""),
        "sad_name": courses.get("sad", {}).get("name", ""),
        "sqa_code": courses.get("sqa", {}).get("code", ""),
        "sqa_name": courses.get("sqa", {}).get("name", ""),
        "sqa_instructor": courses.get("sqa", {}).get("instructor", ""),
        "currency": str(project.get("currency", "")),
        "tax_rate_percent": str(project.get("tax_rate_percent", "")),
    }
    for key, value in (project.get("deadlines") or {}).items():
        values[f"deadline_{key}"] = str(value)
    final = str((project.get("documents") or {}).get("doc01_status", "draft")).lower() == "final"
    values["doc01_status_line"] = ("Version 1.0 — 12 November 2026" if final
                                   else "DRAFT 0.4 — for group review, not yet for submission")
    values["doc01_planned"] = "" if final else " (planned)"
    sqa_final = str((project.get("documents") or {}).get("sqa01_status", "draft")).lower() == "final"
    values["sqa01_status_line"] = ("Version 1.0 — 26 November 2026" if sqa_final
                                   else "DRAFT 0.1 — for group review, not yet for submission")
    doc02_final = str((project.get("documents") or {}).get("doc02_status", "draft")).lower() == "final"
    values["doc02_status_line"] = ("Version 1.0 — December 2026" if doc02_final
                                   else "DRAFT 0.1 — December 2026, for group review, not yet for submission")
    own_final = str((project.get("documents") or {}).get("doc02_individual_status", "draft")).lower() == "final"
    values["doc02_individual_status_line"] = "Version 1.0 — December 2026" if own_final else "DRAFT 0.1 — December 2026, for my own review"
    sqa02 = str((project.get("documents") or {}).get("sqa02_laith_status", "draft")).lower() == "final"
    values["sqa02_laith_status_line"] = "Version 1.0 — December 2026" if sqa02 else "DRAFT 0.1 — December 2026, for my own review"
    values["laith_student_id"] = str((project.get("student_ids") or {}).get("Laith Hindawi", "StudentID"))
    return values


def substitute(text: str, values: dict[str, str]) -> str:
    def repl(match: re.Match) -> str:
        key = match.group(1)
        if key not in values:
            raise KeyError(f"Unknown placeholder {{{{{key}}}}}")
        return values[key]
    return re.sub(r"\{\{\s*([a-z0-9_]+)\s*\}\}", repl, text)


# --------------------------------------------------------------------------- helpers
def esc(text: str) -> str:
    """Escape a value for a Markdown pipe-table cell."""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def pipe_table(headers: list[str], widths: list[int], rows: list[list[str]], caption: str | None = None) -> str:
    """Pandoc pipe table. `widths` are relative column widths (number of dashes)."""
    assert len(headers) == len(widths)
    out = []
    out.append("| " + " | ".join(headers) + " |")
    out.append("|" + "|".join("-" * max(3, w) for w in widths) + "|")
    for row in rows:
        out.append("| " + " | ".join(esc(c) for c in row) + " |")
    text = "\n".join(out)
    if caption:
        text += f"\n\nTable: {caption}"
    return text + "\n"


def uc_index(req: dict) -> dict[str, list[str]]:
    """FR id -> list of UC ids that reference it."""
    index: dict[str, list[str]] = {}
    for uc in req["use_cases"]:
        for fr in uc.get("frs", []):
            index.setdefault(fr, []).append(uc["id"])
    return index


def feature_name(req: dict, fid: str) -> str:
    return next(f["name"] for f in req["features"] if f["id"] == fid)


# --------------------------------------------------------------------------- generators
def gen_features(req: dict, _args: list[str]) -> str:
    frs_by_feature: dict[str, list[str]] = {}
    for fr in req["functional"]:
        frs_by_feature.setdefault(fr["feature"], []).append(fr["id"])
    ucs_by_feature: dict[str, set[str]] = {}
    idx = uc_index(req)
    for fr in req["functional"]:
        ucs_by_feature.setdefault(fr["feature"], set()).update(idx.get(fr["id"], []))
    rows = []
    for f in req["features"]:
        ids = frs_by_feature.get(f["id"], [])
        span = ("—" if not ids else ids[0] if len(ids) == 1 else ", ".join(ids) if len(ids) == 2
                else f"{ids[0]}–{ids[-1]}")
        ucs = sorted(ucs_by_feature.get(f["id"], set()), key=lambda u: int(u[2:]))
        rows.append([f["id"], f["name"], PRIORITY_LABEL[f["priority"]], f["summary"], span, ", ".join(ucs)])
    return pipe_table(["ID", "Feature", "Priority", "What it covers", "Requirements", "Use cases"],
                      [5, 17, 8, 44, 12, 14], rows, "Main features of the system")


def gen_business_rules(req: dict, _args: list[str]) -> str:
    rows = [[b["id"], b["text"]] for b in req["business_rules"]]
    return pipe_table(["ID", "Business rule"], [6, 94], rows, "Business rules referenced by the requirements")


def gen_fr_table(req: dict, args: list[str]) -> str:
    fid = args[0]
    idx = uc_index(req)
    rows = []
    for fr in req["functional"]:
        if fr["feature"] != fid:
            continue
        rows.append([fr["id"], fr["text"], PRIORITY_LABEL[fr["priority"]], fr["acceptance"], fr["verification"],
                     ", ".join(idx.get(fr["id"], []))])
    return pipe_table(["ID", "Requirement", "Priority", "Acceptance criterion", "Ver.", "Use cases"],
                      [6, 37, 7, 35, 5, 10], rows,
                      f"Functional requirements — {fid} {feature_name(req, fid)}")


def gen_fr_summary(req: dict, _args: list[str]) -> str:
    rows = []
    totals = {"MUST": 0, "SHOULD": 0, "COULD": 0}
    for f in req["features"]:
        counts = {"MUST": 0, "SHOULD": 0, "COULD": 0}
        for fr in req["functional"]:
            if fr["feature"] == f["id"]:
                counts[fr["priority"]] += 1
        for k in totals:
            totals[k] += counts[k]
        rows.append([f"{f['id']} {f['name']}", str(counts["MUST"]), str(counts["SHOULD"]), str(counts["COULD"]),
                     str(sum(counts.values()))])
    rows.append(["**Total**", f"**{totals['MUST']}**", f"**{totals['SHOULD']}**", f"**{totals['COULD']}**",
                 f"**{sum(totals.values())}**"])
    return pipe_table(["Feature", "Must", "Should", "Could", "Total"], [52, 12, 12, 12, 12], rows,
                      "Number of functional requirements by feature and priority")


def gen_nfr_table(req: dict, _args: list[str]) -> str:
    rows = []
    for n in req["nonfunctional"]:
        rows.append([n["id"], f"{n['characteristic']} — {n['sub']}", n["text"], n["target"], n["measurement"],
                     PRIORITY_LABEL[n["priority"]]])
    return pipe_table(["ID", "Quality characteristic (ISO/IEC 25010:2023)", "Requirement", "Measurable target",
                       "How it is measured", "Priority"],
                      [8, 15, 33, 15, 21, 8], rows, "Non-functional properties")


def gen_nfr_summary(req: dict, _args: list[str]) -> str:
    rows = []
    for char in ISO25010_2023:
        ids = [n["id"] for n in req["nonfunctional"] if n["characteristic"] == char]
        subs = sorted({n["sub"] for n in req["nonfunctional"] if n["characteristic"] == char})
        noted = {n["name"] for n in req.get("quality_notes", [])}
        if not ids and char in noted:
            rows.append([char, "—", "See the note below the table"])
        else:
            rows.append([char, ", ".join(ids) if ids else "—", ", ".join(subs) if subs else "—"])
    return pipe_table(["Characteristic", "Non-functional properties", "Sub-characteristics addressed"],
                      [24, 34, 42], rows, "Coverage of the ISO/IEC 25010:2023 quality characteristics")


def gen_quality_notes(req: dict, _args: list[str]) -> str:
    return "\n".join(f"**{n['name']}.** {n['text']}\n" for n in req.get("quality_notes", []))


def gen_dc_table(req: dict, _args: list[str]) -> str:
    rows = [[c["id"], c["type"], c["text"], c["rationale"]] for c in req["constraints"]]
    return pipe_table(["ID", "Type", "Constraint", "Reason"], [6, 11, 46, 37], rows, "Design constraints")


def gen_assumptions(req: dict, _args: list[str]) -> str:
    return "\n".join(f"- **{a['id']}** — {a['text']}" for a in req["assumptions"]) + "\n"


def gen_out_of_scope(req: dict, _args: list[str]) -> str:
    return "\n".join(f"- {item}" for item in req["out_of_scope"]) + "\n"


def gen_actors(req: dict, _args: list[str]) -> str:
    rows = [[a["name"], a["kind"], a["description"]] for a in req["actors"]]
    return pipe_table(["Actor", "Kind", "Description"], [16, 18, 66], rows, "Actors")


def _relationships(req: dict, uc: dict) -> str:
    parts = []
    for inc in req.get("includes", []):
        if inc["from"] == uc["id"]:
            parts.append(f"includes {inc['to']}")
        if inc["to"] == uc["id"]:
            parts.append(f"included by {inc['from']}")
    if uc.get("extends"):
        parts.append(f"extends {uc['extends']['uc']} at '{uc['extends']['point']}'")
    for other in req["use_cases"]:
        if other.get("extends", {}).get("uc") == uc["id"]:
            parts.append(f"extended by {other['id']} at '{other['extends']['point']}'")
    return "; ".join(parts) if parts else "—"


def gen_uc_descriptions(req: dict, _args: list[str]) -> str:
    out = []
    for uc in req["use_cases"]:
        out.append(f"### {uc['id']} — {uc['name']}\n")
        secondary = ", ".join(uc.get("secondary") or []) or "—"
        out.append(f"**Primary actor:** {uc['primary']}  ·  **Secondary actors:** {secondary}  ·  "
                   f"**Relationships:** {_relationships(req, uc)}\n")
        out.append(f"**Goal:** {uc['goal']}\n")
        pre = "; ".join(p.rstrip(". ") for p in (uc.get("preconditions") or []))
        out.append(f"**Preconditions:** {pre + '.' if pre else 'None.'}\n")
        out.append("**Main flow:**\n")
        out.extend(f"{i}. {step}" for i, step in enumerate(uc["main_flow"], 1))
        out.append("")
        if uc.get("alternatives"):
            out.append("**Alternative and exception flows:**\n")
            out.extend(f"- {alt}" for alt in uc["alternatives"])
            out.append("")
        out.append(f"**Postconditions:** {' '.join(uc.get('postconditions') or ['None.'])}\n")
        out.append(f"**Related requirements:** {', '.join(uc['frs'])}\n")
    return "\n".join(out) + "\n"


def gen_fr_all(req: dict, _args: list[str]) -> str:
    idx = uc_index(req)
    rows = [[fr["id"], f"{fr['feature']} {feature_name(req, fr['feature'])}", fr["text"], PRIORITY_LABEL[fr["priority"]],
             fr["acceptance"], fr["verification"], ", ".join(idx.get(fr["id"], []))] for fr in req["functional"]]
    return pipe_table(["ID", "Function", "Requirement", "Priority", "Acceptance criterion", "Ver.", "Use case"],
                      [5, 11, 33, 7, 33, 4, 7], rows, "Functional requirements")


def gen_uc_short(req: dict, _args: list[str]) -> str:
    rows = [[uc["id"], uc["name"], uc["primary"] + (f"; {', '.join(uc['secondary'])}" if uc.get("secondary") else ""),
             uc["short"], ", ".join(uc["frs"])] for uc in req["use_cases"]]
    return pipe_table(["ID", "Use case", "Actors", "Short description", "Realises"],
                      [6, 14, 18, 52, 10], rows, "Main use cases")


def gen_fr_compact(req: dict, _args: list[str]) -> str:
    idx = uc_index(req)
    rows = [[fr["id"], fr["text"], PRIORITY_LABEL[fr["priority"]], fr["verification"], ", ".join(idx.get(fr["id"], []))]
            for fr in req["functional"]]
    return pipe_table(["ID", "Requirement", "Priority", "Ver.", "Use case"], [6, 72, 8, 5, 9], rows,
                      "Functional requirements (verification: T = test)")


def gen_nfr_compact(req: dict, _args: list[str]) -> str:
    rows = [[n["id"], f"{n['characteristic']} — {n['sub']}", n["text"], n["target"], PRIORITY_LABEL[n["priority"]]]
            for n in req["nonfunctional"]]
    return pipe_table(["ID", "ISO/IEC 25010:2023 characteristic", "Requirement", "Target", "Priority"],
                      [6, 20, 50, 16, 8], rows, "Non-functional properties")


def gen_dc_compact(req: dict, _args: list[str]) -> str:
    rows = [[c["id"], c["type"], c["text"]] for c in req["constraints"]]
    return pipe_table(["ID", "Type", "Constraint"], [6, 12, 82], rows, "Design constraints")


def gen_uc_fr_matrix(req: dict, _args: list[str]) -> str:
    rows = [[uc["id"], uc["name"], uc["primary"], ", ".join(uc["frs"])] for uc in req["use_cases"]]
    return pipe_table(["Use case", "Name", "Primary actor", "Functional requirements realised"],
                      [9, 22, 19, 50], rows, "Use cases and the functional requirements they realise")


def gen_ailog(_req: dict, args: list[str]) -> str:
    course = (args[0] if args else "sad").upper()
    first = next((int(a[5:]) for a in args if a.startswith("from=")), 0)  # e.g. from=20: only LOG-20 and later
    rows = []
    for r in load_ailog():
        if int(r["id"].split("-")[1]) < first:
            continue
        if r["course"].upper() not in (course, "BOTH"):
            continue
        if course == "SAD":
            rows.append([r["id"], r["date"], r["student"], r["prompt_short"], r["ai_output"], r["decision"], r["reason"]])
        else:
            rows.append([r["id"], r["date"], r["student"], r["tool"], r["prompt_short"], r["ai_output"],
                         f"{r['decision']} — {r['reason']}"])
    if course == "SAD":
        return pipe_table(["#", "Date", "Student", "Prompt (short)", "What the AI suggested",
                           "Decision" if "compact" in args else "Decision (keep, change, reject)", "Reason"],
                          [6, 9, 9, 24, 30, 10, 12] if first else [6, 10, 9, 22, 23, 11, 19], rows, "AI-use log")
    return pipe_table(["#", "Date", "Student", "Tool", "Prompt (short)", "Output used", "Change / reject and why"],
                      [6, 10, 9, 10, 22, 21, 22], rows, "AI-use log")


def gen_validation_table(req: dict, _args: list[str]) -> str:
    # Imported lazily to avoid a circular import (req_lint uses doclib).
    from req_lint import validate_all
    results = validate_all(req)
    rows = []
    for rid, res in results.items():
        marks = [("(✓)" if res[c].get("partial") else "✓") if res[c]["ok"] else "✗"
                 for c in ("necessary", "unambiguous", "complete", "singular", "feasible", "verifiable")]
        notes = "; ".join(res[c]["note"] for c in res if res[c].get("note"))
        rows.append([rid, *marks, notes])
    return pipe_table(["ID", "Nec.", "Unamb.", "Compl.", "Sing.", "Feas.", "Verif.", "Remarks"],
                      [8, 6, 8, 7, 6, 6, 6, 53], rows,
                      "Validation of every requirement against the ISO/IEC/IEEE 29148 characteristics")


def gen_diagram_sources(_req: dict, args: list[str]) -> str:
    out = []
    files = ["_style.iuml", "_project.iuml", *[a if a.endswith(".puml") else f"{a}.puml" for a in args]]
    for i, name in enumerate(files, 1):
        path = DIAGRAM_SRC / name
        source = path.read_text(encoding="utf-8").rstrip()
        out.append(f"**D.{i} `{name}`**\n")
        out.append("```text\n" + source + "\n```\n")
    return "\n".join(out)


# --------------------------------------------------------------------------- Document 02 (docs/design/design.yml)
def _ranges(ids: list[str]) -> str:
    """['FR1','FR2','FR3','NFR5'] -> 'FR1–FR3, NFR5'."""
    out: list[list[str]] = []
    for i in ids:
        pre, num = re.match(r"([A-Z]+)(\d+)", i).groups()
        if out and out[-1][-1] == f"{pre}{int(num) - 1}":
            out[-1].append(i)
        else:
            out.append([i])
    return ", ".join(", ".join(r) if len(r) < 3 else f"{r[0]}–{r[-1]}" for r in out)


def gen_stakeholders(_req: dict, _args: list[str]) -> str:
    rows = [[s["id"], s["name"], s["interest"]] for s in load_design()["stakeholders"]]
    return pipe_table(["ID", "Stakeholder", "What they want from the system"], [6, 22, 72], rows, "Stakeholders")


def gen_concerns(_req: dict, _args: list[str]) -> str:
    d = load_design()
    vp = {v["id"]: v["name"] for v in d["viewpoints"]}
    rows = [[c["id"], c["text"], _ranges(c["stakeholders"]), _ranges(c["requirements"]),
             ", ".join(vp[v] for v in c["views"]), _ranges(c["decisions"])] for c in d["concerns"]]
    return pipe_table(["ID", "Concern", "Held by", "Requirement", "Viewpoint", "Decision"],
                      [6, 35, 11, 13, 24, 11], rows, "Concerns, and the viewpoint and decision that answer each one")


def gen_viewpoints(_req: dict, _args: list[str]) -> str:
    d = load_design()
    rows = [[v["name"], ", ".join(c["id"] for c in d["concerns"] if v["id"] in c["views"]), v["model"], v["section"]]
            for v in d["viewpoints"]]
    return pipe_table(["Viewpoint (IEEE 1016)", "Concerns", "Models used", "View"], [21, 26, 38, 15], rows,
                      "Viewpoints used in this document")


def gen_components(_req: dict, args: list[str]) -> str:
    screens = args[0] if args else "§7"  # section of the screen table in the document that uses this table
    rows = [[f"**{c['name']}** ({c['layer']})", c["does"].replace("§7", screens.replace("_", " ")), c["not"], _ranges(c["reqs"])]
            for c in load_design()["components"]]
    return pipe_table(["Component (layer)", "Responsibility", "It must not", "Requirements"],
                      [20, 39, 24, 17], rows, "Components and their responsibilities")


def gen_decisions(_req: dict, _args: list[str]) -> str:
    rows = []
    for a in load_design()["decisions"]:
        rejected = " ".join(f"**{n}:** {why}." for n, why in a["rejected"])
        rows.append([f"**{a['id']} {a['title']}** ({', '.join(a['concerns'])})", f"{a['context']} **So:** {a['decision']}",
                     rejected, a["consequences"]])
    return pipe_table(["Decision (concerns)", "Why, and what we decided", "Rejected alternatives", "Consequences"],
                      [17, 29, 28, 26], rows, "Architecture decisions and their rationale")


def gen_screens(_req: dict, _args: list[str]) -> str:
    rows = [[f"**{s['id']}** {s['name']}", s["who"], s["do"], ", ".join(s["reqs"])] for s in load_design()["screens"]]
    return pipe_table(["Screen", "For", "What the user can do there", "Realises"], [20, 10, 60, 10], rows, "Screens")


def gen_design_coverage(req: dict, _args: list[str]) -> str:
    d, idx = load_design(), uc_index(req)
    rows = []
    for fr in req["functional"]:
        i = fr["id"]
        parts = ", ".join(c["name"] for c in d["components"] if i in c["reqs"] and c["id"] not in ("CMP-WEB", "CMP-API"))
        rows.append([f"{i} ({', '.join(idx.get(i, []))})", parts, d["figures"][i] + "; " + ", ".join(s["id"] for s in d["screens"] if i in s["reqs"])])
    for n in req["nonfunctional"]:
        rows.append([f"{n['id']} ({n['characteristic']})", d["tactics"][n["id"]],
                     "; ".join(dict.fromkeys(v["section"][:2] for c in d["concerns"] if n["id"] in c["requirements"] for v in d["viewpoints"] if v["id"] in c["views"]))])
    return pipe_table(["Requirement", "Realised or supported by", "Shown in"], [26, 55, 19], rows,
                      "Every requirement has a place in the design")


GENERATORS = {
    "stakeholders": gen_stakeholders,
    "concerns": gen_concerns,
    "viewpoints": gen_viewpoints,
    "components": gen_components,
    "decisions": gen_decisions,
    "screens": gen_screens,
    "design-coverage": gen_design_coverage,
    "features": gen_features,
    "business-rules": gen_business_rules,
    "fr-table": gen_fr_table,
    "fr-summary": gen_fr_summary,
    "nfr-table": gen_nfr_table,
    "nfr-summary": gen_nfr_summary,
    "quality-notes": gen_quality_notes,
    "dc-table": gen_dc_table,
    "assumptions": gen_assumptions,
    "out-of-scope": gen_out_of_scope,
    "actors": gen_actors,
    "uc-descriptions": gen_uc_descriptions,
    "uc-fr-matrix": gen_uc_fr_matrix,
    "fr-compact": gen_fr_compact,
    "nfr-compact": gen_nfr_compact,
    "dc-compact": gen_dc_compact,
    "fr-all": gen_fr_all,
    "uc-short": gen_uc_short,
    "ailog": gen_ailog,
    "validation-table": gen_validation_table,
    "diagram-sources": gen_diagram_sources,
}

DIRECTIVE = re.compile(r"^<!--\s*gen:([a-z\-]+)((?:\s+[^\s>]+)*)\s*-->\s*$", re.MULTILINE)


def expand_directives(text: str, req: dict) -> str:
    def repl(match: re.Match) -> str:
        name = match.group(1)
        args = match.group(2).split()
        if name not in GENERATORS:
            raise KeyError(f"Unknown generator '{name}'")
        return GENERATORS[name](req, args)
    return DIRECTIVE.sub(repl, text)
