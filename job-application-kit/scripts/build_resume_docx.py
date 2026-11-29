#!/usr/bin/env python3
"""Build a plain one-page resume .docx from a JSON file, then check the page count.

Usage:
    python3 build_resume_docx.py resume.json "Resume - Company - Role.docx"

Needs: python-docx (pip install python-docx).
Page check: if LibreOffice (soffice) is installed, the .docx is converted to PDF
next to it and the page count is printed. Otherwise it prints a word-count estimate.

Input JSON shape (all text must come from the master work list):
{
  "name": "Full Name",
  "contact": "City | phone | email | linkedin",
  "headline": "Product Manager - Payments and Automation",
  "summary": "Two-line summary with 2-3 numbers.",
  "experience": [
    {"title": "Product Owner", "company": "Company", "location": "London",
     "dates": "Feb 2023 - Present", "bullets": ["Problem -> what I did -> result", "..."]}
  ],
  "projects": ["optional one-liners"],
  "skills": ["Product: ...", "Tools: ..."],
  "education": ["Degree, University, Year", "Certifications: ..."]
}
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

try:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt
except ImportError:
    sys.exit("python-docx is missing. Run: pip install python-docx")

FONT = "Calibri"
BODY_PT = 10
HEADING_PT = 10.5
NAME_PT = 15
MARGIN_CM = 1.3


def set_spacing(p, before=0, after=0):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = 1.0


def add_run(p, text, bold=False, italic=False, size=BODY_PT):
    r = p.add_run(text)
    r.bold = bold
    r.italic = italic
    r.font.size = Pt(size)
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    return r


def bottom_border(p):
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "4"), ("w:space", "1"), ("w:color", "808080")):
        b.set(qn(k), v)
    bdr.append(b)
    pPr.append(bdr)


def heading(doc, text):
    p = doc.add_paragraph()
    set_spacing(p, before=5, after=1)
    add_run(p, text.upper(), bold=True, size=HEADING_PT)
    bottom_border(p)


def bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    set_spacing(p)
    p.paragraph_format.left_indent = Cm(0.45)
    p.paragraph_format.first_line_indent = Cm(-0.3)
    add_run(p, text)


def build(data, out_path):
    doc = Document()
    for s in doc.sections:
        s.top_margin = s.bottom_margin = s.left_margin = s.right_margin = Cm(MARGIN_CM)
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(BODY_PT)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_spacing(p)
    add_run(p, data["name"], bold=True, size=NAME_PT)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_spacing(p)
    add_run(p, data.get("contact", ""))
    if data.get("headline"):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_spacing(p, before=2)
        add_run(p, data["headline"], bold=True)

    if data.get("summary"):
        heading(doc, "Summary")
        p = doc.add_paragraph()
        set_spacing(p)
        add_run(p, data["summary"])

    heading(doc, "Experience")
    for i, job in enumerate(data.get("experience", [])):
        p = doc.add_paragraph()
        set_spacing(p, before=3 if i else 0)
        add_run(p, f"{job['title']}, {job['company']}", bold=True)
        tail = " | ".join(x for x in (job.get("location"), job.get("dates")) if x)
        if tail:
            add_run(p, f" | {tail}")
        for b in job.get("bullets", []):
            bullet(doc, b)

    if data.get("projects"):
        heading(doc, "Projects")
        for b in data["projects"]:
            bullet(doc, b)

    for title, key in (("Skills", "skills"), ("Education and certifications", "education")):
        if data.get(key):
            heading(doc, title)
            for line in data[key]:
                p = doc.add_paragraph()
                set_spacing(p)
                add_run(p, line)

    doc.save(out_path)


def count_words(data):
    parts = [data.get("name", ""), data.get("contact", ""), data.get("headline", ""), data.get("summary", "")]
    for j in data.get("experience", []):
        parts += [j.get("title", ""), j.get("company", "")] + j.get("bullets", [])
    for k in ("projects", "skills", "education"):
        parts += data.get(k, [])
    return len(" ".join(parts).split())


def pdf_pages(docx_path):
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        return None
    outdir = os.path.dirname(os.path.abspath(docx_path))
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run(
            [soffice, f"-env:UserInstallation=file://{profile}", "--headless",
             "--convert-to", "pdf", "--outdir", outdir, docx_path],
            check=True, capture_output=True, timeout=180,
        )
    pdf = os.path.splitext(os.path.abspath(docx_path))[0] + ".pdf"
    raw = open(pdf, "rb").read()
    return len(re.findall(rb"/Type\s*/Page[^s]", raw)), pdf


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2]
    build(data, out)
    words = count_words(data)
    print(f"Saved {out} ({words} words)")
    try:
        res = pdf_pages(out)
    except Exception as e:  # conversion failed; fall back to estimate
        res = None
        print(f"PDF conversion failed: {e}")
    if res:
        pages, pdf = res
        print(f"PDF: {pdf}")
        print(f"PAGES: {pages}" + ("  OK - fits one page" if pages == 1 else "  TOO LONG - cut the weakest bullet and rebuild"))
    else:
        verdict = "likely fits one page" if words <= 550 else "likely MORE than one page - cut the weakest bullet"
        print(f"No LibreOffice, page count not checked. Estimate: {verdict} (aim for 450-550 words).")


if __name__ == "__main__":
    main()
