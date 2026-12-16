"""'Atelier' document theme — an editorial look for the Threadline documents.

Serif headings (Georgia) with the section number in terracotta, Segoe UI body text, a lookbook-style cover page,
tables with an ink header row, sand banding and no vertical lines, and a running header with the page number.
Used by tools/build_docs.py for documents whose spec has "theme": "atelier".
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pypandoc
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

INK = "1F2430"
ACCENT = "B4532A"     # terracotta
SAND = "F4EFE8"
RULE = "D9D2C7"
GREY = "6B6B6B"
SERIF = "Georgia"
SANS = "Segoe UI"


def _rgb(hex_: str) -> RGBColor:
    return RGBColor.from_string(hex_)


def _set_font(rpr_owner, name: str) -> None:
    rpr = rpr_owner.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(attr), name)
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if rfonts.get(qn(attr)) is not None:
            del rfonts.attrib[qn(attr)]


def _spacing(run_or_style_rpr_owner, twentieths: int) -> None:
    rpr = run_or_style_rpr_owner.get_or_add_rPr()
    sp = OxmlElement("w:spacing")
    sp.set(qn("w:val"), str(twentieths))
    rpr.append(sp)


def _border(p_pr, side: str, color: str, size_eighths: int, space: int = 4) -> None:
    pbdr = p_pr.find(qn("w:pBdr"))
    if pbdr is None:
        pbdr = OxmlElement("w:pBdr")
        p_pr.append(pbdr)
    el = OxmlElement(f"w:{side}")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(size_eighths))
    el.set(qn("w:space"), str(space))
    el.set(qn("w:color"), color)
    pbdr.append(el)


def _field(paragraph, instruction: str, size: float, color: str) -> None:
    def run(child):
        r = OxmlElement("w:r")
        rpr = OxmlElement("w:rPr")
        sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rpr.append(sz)
        c = OxmlElement("w:color"); c.set(qn("w:val"), color); rpr.append(c)
        r.append(rpr)
        r.append(child)
        return r
    for kind in ("begin",):
        fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); paragraph._p.append(run(fc))
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instruction} "
    paragraph._p.append(run(it))
    fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "separate"); paragraph._p.append(run(fc))
    t = OxmlElement("w:t"); t.text = "1"; paragraph._p.append(run(t))
    fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), "end"); paragraph._p.append(run(fc))


# --------------------------------------------------------------------------- reference document
def make_reference(path: Path, header_text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([pypandoc.get_pandoc_path(), "-o", str(path), "--print-default-data-file", "reference.docx"], check=True)
    doc = Document(str(path))
    styles = {s.name: s for s in doc.styles}

    def style(name, font, size, color=INK, bold=None, italic=None, before=None, after=None, line=None):
        s = styles.get(name)
        if s is None:
            return None
        _set_font(s.element, font)
        s.font.size = Pt(size)
        s.font.color.rgb = _rgb(color)
        if bold is not None:
            s.font.bold = bold
        if italic is not None:
            s.font.italic = italic
        pf = s.paragraph_format
        if before is not None:
            pf.space_before = Pt(before)
        if after is not None:
            pf.space_after = Pt(after)
        if line is not None:
            pf.line_spacing = line
        return s

    for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
        style(name, SANS, 9.5, INK, after=5, line=1.15)
    h1 = style("Heading 1", SERIF, 17, INK, bold=False, before=20, after=8)
    if h1 is not None:
        h1.paragraph_format.keep_with_next = True
        h1.paragraph_format.page_break_before = False
        _border(h1.element.get_or_add_pPr(), "bottom", RULE, 6, 4)
    h2 = style("Heading 2", SERIF, 13, INK, bold=False, before=12, after=4)
    if h2 is not None:
        h2.paragraph_format.keep_with_next = True
    tc = style("Table Caption", SANS, 8, ACCENT, bold=True, italic=False, before=8, after=3)
    if tc is not None:
        tc.font.all_caps = True
        _spacing(tc.element, 20)
        tc.paragraph_format.keep_with_next = True
    style("Image Caption", SANS, 8, GREY, italic=True, before=2, after=8)
    style("Source Code", "Consolas", 7.5, INK)
    style("Title", SERIF, 34, INK, bold=False, before=0, after=6)
    style("Subtitle", SANS, 11, GREY, italic=False, after=4)
    style("Author", SANS, 10.5, INK, after=2)
    style("Date", SANS, 9.5, ACCENT, after=2)

    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21.0), Cm(29.7)
    section.left_margin = section.right_margin = Cm(2.2)
    section.top_margin, section.bottom_margin = Cm(2.2), Cm(2.0)
    section.header_distance = Cm(1.0)
    section.different_first_page_header_footer = True
    hp = section.header.paragraphs[0]
    hp.paragraph_format.tab_stops.add_tab_stop(Cm(16.6), alignment=2)  # right tab
    r = hp.add_run(header_text)
    r.font.size = Pt(7.5)
    r.font.color.rgb = _rgb(GREY)
    r.font.all_caps = True
    _set_font(r._r, SANS)
    _spacing(r._r, 30)
    hp.add_run("\t")
    _field(hp, "PAGE", 9, ACCENT)
    _border(hp._p.get_or_add_pPr(), "bottom", RULE, 4, 4)
    doc.save(str(path))


# --------------------------------------------------------------------------- post-processing
def _shade(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    for old in tc_pr.findall(qn("w:shd")):
        tc_pr.remove(old)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def _table(table) -> None:
    tbl_pr = table._tbl.tblPr
    for old in tbl_pr.findall(qn("w:tblBorders")):
        tbl_pr.remove(old)
    borders = OxmlElement("w:tblBorders")
    for edge, sz, color in (("top", 12, INK), ("bottom", 8, INK), ("insideH", 4, RULE),
                            ("left", 0, "FFFFFF"), ("right", 0, "FFFFFF"), ("insideV", 0, "FFFFFF")):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single" if sz else "nil")
        if sz:
            el.set(qn("w:sz"), str(sz)); el.set(qn("w:space"), "0"); el.set(qn("w:color"), color)
        borders.append(el)
    tbl_pr.append(borders)
    for old in tbl_pr.findall(qn("w:tblCellMar")):
        tbl_pr.remove(old)
    mar = OxmlElement("w:tblCellMar")
    for side, w in (("top", 45), ("bottom", 45), ("left", 90), ("right", 90)):
        el = OxmlElement(f"w:{side}"); el.set(qn("w:w"), str(w)); el.set(qn("w:type"), "dxa"); mar.append(el)
    tbl_pr.append(mar)
    for i, row in enumerate(table.rows):
        tr_pr = row._tr.get_or_add_trPr()
        if tr_pr.find(qn("w:cantSplit")) is None:
            tr_pr.append(OxmlElement("w:cantSplit"))
        if i == 0 and tr_pr.find(qn("w:tblHeader")) is None:
            h = OxmlElement("w:tblHeader"); h.set(qn("w:val"), "true"); tr_pr.append(h)
        for cell in row.cells:
            _shade(cell, INK if i == 0 else (SAND if i % 2 == 0 else "FFFFFF"))
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(1)
                p.paragraph_format.space_after = Pt(1)
                if i == 0:
                    p.paragraph_format.keep_with_next = True
                for run in p.runs:
                    run.font.size = Pt(8)
                    _set_font(run._r, SANS)
                    if i == 0:
                        run.font.bold = True
                        run.font.color.rgb = _rgb("FFFFFF")


def _heading_numbers(doc) -> None:
    """Colour the leading section number of each Heading 1 ('3 Analysis …' / 'Appendix A — …')."""
    for p in doc.paragraphs:
        if p.style.name != "Heading 1" or not p.runs:
            continue
        text = p.text
        m = re.match(r"^((?:Appendix [A-Z])|\d+)(\s+(?:—\s+)?)", text)
        if not m:
            continue
        head, sep = m.group(1), m.group(2)
        rest = text[m.end():]
        for r in list(p.runs):
            r._r.getparent().remove(r._r)
        num = p.add_run(head.upper() if head.startswith("Appendix") else head.zfill(2))
        num.font.color.rgb = _rgb(ACCENT)
        _set_font(num._r, SERIF)
        p.add_run("   ")
        p.add_run(rest)


def _lead_ins(doc) -> None:
    """Bold run at the start of a body paragraph ('Purpose.', 'Scope.') becomes the accent colour."""
    for p in doc.paragraphs:
        if p.style.name not in ("Body Text", "First Paragraph", "Compact") or not p.runs:
            continue
        first = p.runs[0]
        if first.bold:
            first.font.color.rgb = _rgb(ACCENT)


def _cover(doc, kicker: str) -> None:
    paras = doc.paragraphs
    title = next((p for p in paras if p.style.name == "Title"), None)
    date = next((p for p in paras if p.style.name == "Date"), None)
    if title is None:
        return
    # kicker above the title
    k = title.insert_paragraph_before()
    run = k.add_run(kicker)
    run.font.size = Pt(10)
    run.font.color.rgb = _rgb(ACCENT)
    run.font.bold = True
    _set_font(run._r, SANS)
    _spacing(run._r, 80)
    k.paragraph_format.space_before = Pt(150)
    k.paragraph_format.space_after = Pt(18)
    # thin rule under the title
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    _border(title._p.get_or_add_pPr(), "bottom", ACCENT, 12, 10)
    title.paragraph_format.space_after = Pt(14)
    for p in paras:
        if p.style.name in ("Subtitle", "Author", "Date"):
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if p.style.name == "Author":
            p.paragraph_format.space_before = Pt(60)
    if date is not None:
        date.add_run().add_break(WD_BREAK.PAGE)


def postprocess(doc, kicker: str) -> None:
    _cover(doc, kicker)
    for table in doc.tables:
        _table(table)
    _heading_numbers(doc)
    _lead_ins(doc)
