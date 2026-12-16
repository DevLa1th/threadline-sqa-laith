"""Build the course documents.

  1. Writes docs/diagrams/src/_project.iuml from PROJECT.yaml and renders every *.puml to PNG.
  2. Expands {{placeholders}} and <!-- gen:... --> directives (tables generated from requirements.yml).
  3. Converts Markdown → DOCX with Pandoc (bundled by pypandoc_binary) and a styled reference document.
  4. Post-processes the DOCX (table borders, header rows, compact table text, cover page break).
  5. Uses Microsoft Word (Windows, if installed) to update the table of contents / fields and export PDF.

Usage:  python tools/build_docs.py [--diagrams-only] [--no-pdf]
Output: dist/docs/*.docx and *.pdf
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pypandoc
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

from doclib import DIAGRAM_SRC, ROOT, expand_directives, load_project, load_requirements, project_vars, substitute

DIAGRAM_OUT = ROOT / "docs" / "diagrams" / "out"
BUILD = ROOT / "dist" / "build"
OUT = ROOT / "dist" / "docs"
TEMPLATE = ROOT / "tools" / "templates" / "reference.docx"

DOCUMENTS = [
    # The six deliverables of the Phase 1 card, nothing else — the file to upload.
    {"src": ROOT / "docs" / "sad" / "01-analysis-deliverables.md", "name": "{{shop_name}}_SAD_Document-01_Analysis",
     "compact": True},
    # The full version with introduction and the appendices of the PDF brief (AI log, validation table, critiques).
    {"src": ROOT / "docs" / "sad" / "01-analysis.md", "name": "{{shop_name}}_SAD_Document-01_Analysis_full-with-appendices"},
    # SQA Phase 1 (603490): SQA plan v1 — analysis and design.
    {"src": ROOT / "docs" / "sqa" / "01-sqa-plan-v1.md", "name": "{{shop_name}}_SQA_Phase-1_SQA-Plan-v1", "compact": True,
     "theme": "atelier", "header": "{{shop_name}}   |   SQA Plan v1 — Analysis and Design", "kicker": "THREADLINE"},
    # SAD Phase 2 (603405): Document 02 — Design.
    {"src": ROOT / "docs" / "sad" / "02-design.md", "name": "{{shop_name}}_SAD_Document-02_Design", "compact": True,
     "theme": "atelier", "header": "{{shop_name}}   |   Document 02 — Design", "kicker": "THREADLINE"},
    # SAD Phase 2, Laith's individual document: dynamic model, UI behaviour, architectural style.
    {"src": ROOT / "docs" / "sad" / "02-individual-laith.md", "name": "{{shop_name}}_SAD_Phase-2_Laith-Hindawi", "compact": True,
     "theme": "atelier", "header": "{{shop_name}}   |   Phase 2 — Design", "kicker": "THREADLINE"},
    # Defense note for Waleed: how AI was used in his parts of both projects (not a submission).
    # SQA Phase 2, Laith's individual implementation note (brief file name: 603490-[Project]-[Student ID]-Phase2).
    {"src": ROOT / "docs" / "sqa" / "02-sqa-phase2-laith.md", "name": "603490-{{shop_name}}-{{laith_student_id}}-Phase2", "compact": True,
     "theme": "atelier", "header": "{{shop_name}}   |   SQA Phase 2 — Implementation note", "kicker": "THREADLINE"},
    {"src": ROOT / "docs" / "defense" / "03-ai-use-waleed.md", "name": "{{shop_name}}_AI-Use_Waleed-Parts", "compact": True,
     "theme": "atelier", "header": "{{shop_name}}   |   How we used AI — Waleed's parts", "kicker": "THREADLINE"},
]


# --------------------------------------------------------------------------- diagrams
def plantuml_command() -> list[str]:
    jar = ROOT / ".tools" / "plantuml.jar"
    java = ROOT / ".tools" / "jre" / "bin" / ("java.exe" if os.name == "nt" else "java")
    if jar.exists() and java.exists():
        return [str(java), "-Djava.awt.headless=true", "-jar", str(jar)]
    if jar.exists() and shutil.which("java"):
        return ["java", "-Djava.awt.headless=true", "-jar", str(jar)]
    if shutil.which("plantuml"):
        return ["plantuml"]
    raise SystemExit("PlantUML not found: put plantuml.jar (and a JRE) in .tools/ or install plantuml. See README.")


def render_diagrams(values: dict[str, str]) -> None:
    (DIAGRAM_SRC / "_project.iuml").write_text(
        "' GENERATED from PROJECT.yaml by tools/build_docs.py — do not edit by hand\n"
        f"!$SHOP_NAME = \"{values['shop_name']}\"\n", encoding="utf-8", newline="\n")
    files = sorted(str(p) for p in DIAGRAM_SRC.glob("*.puml"))
    DIAGRAM_OUT.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(plantuml_command() + ["-tpng", "-charset", "UTF-8", "-o", str(DIAGRAM_OUT), *files],
                            capture_output=True, text=True)
    if result.returncode != 0 or "Error line" in (result.stdout + result.stderr):
        print(result.stdout, result.stderr)
        raise SystemExit("diagram rendering failed")
    print(f"diagrams: rendered {len(files)} file(s) to {DIAGRAM_OUT.relative_to(ROOT)}")


# --------------------------------------------------------------------------- reference.docx
def _add_field(paragraph, instruction: str) -> None:
    def fld(kind: str):
        r = OxmlElement("w:r")
        c = OxmlElement("w:fldChar")
        c.set(qn("w:fldCharType"), kind)
        r.append(c)
        return r
    paragraph._p.append(fld("begin"))
    r = OxmlElement("w:r")
    t = OxmlElement("w:instrText")
    t.set(qn("xml:space"), "preserve")
    t.text = f" {instruction} "
    r.append(t)
    paragraph._p.append(r)
    paragraph._p.append(fld("separate"))
    r = OxmlElement("w:r")
    t = OxmlElement("w:t")
    t.text = "1"
    r.append(t)
    paragraph._p.append(r)
    paragraph._p.append(fld("end"))


def make_reference_docx() -> None:
    TEMPLATE.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([pypandoc.get_pandoc_path(), "-o", str(TEMPLATE), "--print-default-data-file", "reference.docx"],
                   check=True)
    doc = Document(str(TEMPLATE))
    styles = doc.styles
    blue = RGBColor(0x1F, 0x38, 0x64)

    def font(style_name: str, size: float, color: RGBColor | None = None, bold: bool | None = None,
             italic: bool | None = None, name: str = "Calibri") -> None:
        s = next((st for st in styles if st.name == style_name), None)
        if s is None:
            return
        s.font.name = name
        rpr = s.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(qn(attr), name)
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if rfonts.get(qn(attr)) is not None:
                del rfonts.attrib[qn(attr)]
        s.font.size = Pt(size)
        if color is not None:
            s.font.color.rgb = color
        if bold is not None:
            s.font.bold = bold
        if italic is not None:
            s.font.italic = italic

    font("Normal", 10.5)
    for name in ("Body Text", "First Paragraph", "Compact"):
        font(name, 10.5)
        st = next((s for s in styles if s.name == name), None)
        if st is not None:
            st.paragraph_format.space_after = Pt(5)
    font("Title", 28, blue, bold=True)
    font("Subtitle", 14, RGBColor(0x40, 0x40, 0x40))
    font("Author", 12, RGBColor(0x40, 0x40, 0x40))
    font("Date", 12, RGBColor(0x40, 0x40, 0x40))
    for name, size, before, after, page_break in (("Heading 1", 17, 0, 10, True), ("Heading 2", 13.5, 14, 5, False),
                                                  ("Heading 3", 11.5, 10, 4, False), ("Heading 4", 10.5, 8, 3, False)):
        font(name, size, blue, bold=True)
        pf = next(s for s in styles if s.name == name).paragraph_format
        pf.space_before, pf.space_after = Pt(before), Pt(after)
        pf.page_break_before = page_break
        pf.keep_with_next = True
    for name in ("Table Caption", "Image Caption", "Caption"):
        font(name, 9.5, RGBColor(0x40, 0x40, 0x40), italic=True)
    caption = next((s for s in styles if s.name == "Table Caption"), None)
    if caption is not None:  # a table caption stays on the same page as its table
        caption.paragraph_format.keep_with_next = True
    font("TOC Heading", 17, blue, bold=True)
    font("Source Code", 7.5, name="Consolas")
    font("Verbatim Char", 8, name="Consolas")

    section = doc.sections[0]
    section.orientation = WD_ORIENT.PORTRAIT
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2.0)
    section.top_margin, section.bottom_margin = Cm(2.0), Cm(1.8)
    section.different_first_page_header_footer = True
    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _add_field(header, "TITLE")
    for run in header.runs:
        run.font.size = Pt(8.5)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.add_run("Page ")
    _add_field(footer, "PAGE")
    footer.add_run(" of ")
    _add_field(footer, "NUMPAGES")
    doc.save(str(TEMPLATE))


# --------------------------------------------------------------------------- DOCX post-processing
def _shade(cell, hex_color: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def _style_table(table) -> None:
    tbl_pr = table._tbl.tblPr
    for old in tbl_pr.findall(qn("w:tblBorders")):
        tbl_pr.remove(old)
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "A6A6A6")
        borders.append(el)
    tbl_pr.append(borders)
    margins = OxmlElement("w:tblCellMar")
    for side, width in (("top", 30), ("bottom", 30), ("left", 70), ("right", 70)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(width))
        el.set(qn("w:type"), "dxa")
        margins.append(el)
    for old in tbl_pr.findall(qn("w:tblCellMar")):
        tbl_pr.remove(old)
    tbl_pr.append(margins)
    for i, row in enumerate(table.rows):
        tr_pr = row._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit")
        tr_pr.append(cant)
        if i == 0:
            hdr = OxmlElement("w:tblHeader")
            hdr.set(qn("w:val"), "true")
            tr_pr.append(hdr)
        for cell in row.cells:
            if i == 0:
                _shade(cell, "DCE6F2")
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.space_after = Pt(1)
                if i == 0:  # never leave a header row alone at the bottom of a page
                    p.paragraph_format.keep_with_next = True
                for run in p.runs:
                    run.font.size = Pt(8.5)
                    if i == 0:
                        run.font.bold = True


LANDSCAPE_START = "[[LANDSCAPE-START]]"
LANDSCAPE_END = "[[LANDSCAPE-END]]"


def _landscape_sections(doc) -> int:
    """Turn the content between [[LANDSCAPE-START]] and [[LANDSCAPE-END]] marker paragraphs into a landscape
    section. A section's properties live in its last paragraph, so the START marker closes the preceding portrait
    section and the END marker closes the landscape one."""
    import copy

    body = doc.element.body
    final = body.find(qn("w:sectPr"))
    markers = [p for p in doc.paragraphs if p.text.strip() in (LANDSCAPE_START, LANDSCAPE_END)]
    if not markers:
        return 0
    starts = 0
    for p in markers:
        is_start = p.text.strip() == LANDSCAPE_START
        trailing = []
        el = p._p.getnext()
        while el is not None and el is not final:
            if el.tag == qn("w:p") and not "".join(x.text or "" for x in el.iter(qn("w:t"))).strip()                     and el.find(".//" + qn("wp:inline")) is None:
                trailing.append(el)
            elif el.tag != qn("w:bookmarkEnd"):
                break
            el = el.getnext()
        if not is_start and el is final:
            for empty in trailing:
                empty.getparent().remove(empty)
            # Landscape content ends the document: make the last section landscape instead of
            # closing it with a marker, which would leave an empty portrait page behind.
            size = final.find(qn("w:pgSz"))
            w, h = size.get(qn("w:w")), size.get(qn("w:h"))
            size.set(qn("w:w"), h)
            size.set(qn("w:h"), w)
            size.set(qn("w:orient"), "landscape")
            p._p.getparent().remove(p._p)
            continue
        for r in list(p._p.findall(qn("w:r"))):
            p._p.remove(r)
        sect = copy.deepcopy(final)
        title_pg = sect.find(qn("w:titlePg"))
        if title_pg is not None and not (is_start and starts == 0):
            sect.remove(title_pg)  # only the first section has a separate (empty) cover-page header
        if not is_start:
            size = sect.find(qn("w:pgSz"))
            w, h = size.get(qn("w:w")), size.get(qn("w:h"))
            size.set(qn("w:w"), h)
            size.set(qn("w:h"), w)
            size.set(qn("w:orient"), "landscape")
        else:
            starts += 1
        p_pr = p._p.get_or_add_pPr()
        p_pr.append(sect)
    # Pandoc sizes images for the portrait text width; enlarge those inside landscape sections.
    max_w, max_h = int(25.4 * 360000), int(15.2 * 360000)  # EMU (1 cm = 360000 EMU)
    inside = False
    for child in list(body):
        p_pr = child.find(qn("w:pPr")) if child.tag == qn("w:p") else None
        sect = p_pr.find(qn("w:sectPr")) if p_pr is not None else None
        if sect is not None:
            # A portrait sectPr is a START marker (landscape content follows); a landscape one is an END marker.
            inside = sect.find(qn("w:pgSz")).get(qn("w:orient")) != "landscape"
            continue
        if not inside:
            continue
        for extent in child.iter(qn("wp:extent")):
            cx, cy = int(extent.get("cx")), int(extent.get("cy"))
            scale = min(max_w / cx, max_h / cy)
            ncx, ncy = int(cx * scale), int(cy * scale)
            extent.set("cx", str(ncx))
            extent.set("cy", str(ncy))
            inline = extent.getparent()
            for ext in inline.iter(qn("a:ext")):
                if ext.get("cx") is not None:
                    ext.set("cx", str(ncx))
                    ext.set("cy", str(ncy))
    title_pg = final.find(qn("w:titlePg"))
    if title_pg is not None:
        final.remove(title_pg)
    return starts


def postprocess(docx_path: Path, compact: bool = False, theme: str | None = None, kicker: str = "") -> None:
    doc = Document(str(docx_path))
    _landscape_sections(doc)
    if compact:  # sections run on: no new page for every chapter
        for p in doc.paragraphs:
            if p.style.name == "Heading 1":
                p.paragraph_format.page_break_before = False
    body = doc.element.body
    toc = body.find(qn("w:sdt"))
    if toc is not None:  # cover page ends before the table of contents
        p = OxmlElement("w:p")
        r = OxmlElement("w:r")
        br = OxmlElement("w:br")
        br.set(qn("w:type"), "page")
        r.append(br)
        p.append(r)
        toc.addprevious(p)
    if theme == "atelier":
        import theme_atelier
        theme_atelier.postprocess(doc, kicker)
    else:
        for table in doc.tables:
            _style_table(table)
    doc.save(str(docx_path))


def word_update(docx_path: Path, pdf_path: Path | None) -> bool:
    if os.name != "nt":
        print("word: not on Windows — TOC fields will update when the DOCX is opened; no PDF produced")
        return False
    script = ROOT / "tools" / "word_export.ps1"
    cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script), "-Docx", str(docx_path)]
    if pdf_path:
        cmd += ["-Pdf", str(pdf_path)]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    print(result.stdout.strip() or result.stderr.strip())
    return result.returncode == 0


# --------------------------------------------------------------------------- main
def build(doc_spec: dict, values: dict[str, str], req: dict, make_pdf: bool) -> None:
    src: Path = doc_spec["src"]
    name = substitute(doc_spec["name"], values)
    text = src.read_text(encoding="utf-8")
    text = expand_directives(substitute(text, values), req)
    BUILD.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    built_md = BUILD / f"{src.stem}.md"
    built_md.write_text(text, encoding="utf-8", newline="\n")
    check = subprocess.run([sys.executable, str(ROOT / "tools" / "trace_check.py"), "--doc", str(built_md)],
                           capture_output=True, text=True)
    print(check.stdout.strip())
    if check.returncode != 0:
        raise SystemExit("traceability check failed for the built document")
    docx_path = OUT / f"{name}.docx"
    template = TEMPLATE
    if doc_spec.get("theme") == "atelier":
        import theme_atelier
        template = TEMPLATE.parent / "reference-atelier.docx"
        theme_atelier.make_reference(template, substitute(doc_spec.get("header", ""), values))
    try:
        pypandoc.convert_file(
            str(built_md), "docx", outputfile=str(docx_path),
            extra_args=([] if doc_spec.get("compact") else ["--toc", "--toc-depth=2"]) + [f"--reference-doc={template}",
                        f"--resource-path={src.parent}{os.pathsep}{ROOT}", "--metadata=toc-title:Contents"])
    except RuntimeError as exc:
        raise SystemExit(f"pandoc failed: {exc}")
    except PermissionError:
        raise SystemExit(f"{docx_path} is open in another program — close it and build again")
    postprocess(docx_path, compact=bool(doc_spec.get("compact")), theme=doc_spec.get("theme"),
                kicker=substitute(doc_spec.get("kicker", ""), values))
    pdf_path = OUT / f"{name}.pdf" if make_pdf else None
    ok = word_update(docx_path, pdf_path)
    print(f"built {docx_path.relative_to(ROOT)}" + (f" and {pdf_path.relative_to(ROOT)}" if pdf_path and ok else ""))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--diagrams-only", action="store_true")
    parser.add_argument("--no-pdf", action="store_true")
    parser.add_argument("--dist", default="dist", help="output folder (default: dist)")
    parser.add_argument("--only", default="", help="build only documents whose source file name contains this text")
    args = parser.parse_args()
    global BUILD, OUT
    BUILD, OUT = ROOT / args.dist / "build", ROOT / args.dist / "docs"
    values = project_vars(load_project())
    render_diagrams(values)
    if args.diagrams_only:
        return 0
    make_reference_docx()
    req = load_requirements()
    for spec in DOCUMENTS:
        if args.only and args.only not in spec["src"].name:
            continue
        build(spec, values, req, make_pdf=not args.no_pdf)
    from doclib import load_ailog
    pending = [r["id"] for r in load_ailog() if r["decision"] == "pending"]
    if values["doc01_status_line"].startswith("DRAFT"):
        print("WARNING: Document 01 is marked DRAFT (PROJECT.yaml documents.doc01_status) — not for submission yet")
    if pending:
        print(f"WARNING: AI-log decisions still pending for {', '.join(pending)} — the group must decide keep/change/reject")
    return 0


if __name__ == "__main__":
    sys.exit(main())
