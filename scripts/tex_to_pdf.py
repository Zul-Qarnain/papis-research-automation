#!/usr/bin/env python3
"""Render a Papis Research Automation LaTeX dry-run file to PDF with fpdf2.

This is NOT a true TeX compile. Tectonic is installed in this VM but its
first run must download a TeX bundle from relay.fullyjustified.net and that
connection times out from this VM, so no TeX engine can compile the file
here. This script parses the .tex source (title, author, date, sections,
subsections, paragraphs) and the cited entries from references.bib, and
renders a clean academic PDF with the same content and no invented text.

Usage:
  ~/workspace/pdf-venv/bin/python tex_to_pdf.py \
    ~/workspace/research-library/dry-run-rice-yield/rice-yield-prediction-dry-run.tex \
    ~/workspace/research-library/dry-run-rice-yield/references.bib \
    ~/workspace/research-library/dry-run-rice-yield/rice-yield-prediction-dry-run.pdf
"""

import argparse
import re
import sys
from pathlib import Path

from fpdf import FPDF


def clean(text):
    """Strip LaTeX commands and map non-Latin-1 characters to plain text."""
    text = text.replace("``", '"').replace("''", '"')
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2018", "'").replace("\u2019", "'")
    text = text.replace("\u2013", "-").replace("\u2014", "-")
    text = text.replace("\u00b2", "2").replace("\u00b3", "3")
    text = re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\[a-zA-Z]+", "", text)
    text = re.sub(r"[{}]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    # fpdf2 core fonts are Latin-1; drop anything still outside it.
    return text.encode("latin-1", "replace").decode("latin-1")


def parse_tex(path):
    text = Path(path).read_text(encoding="utf-8")
    title = re.search(r"\\title\{([^}]*)\}", text)
    author = re.search(r"\\author\{([^}]*)\}", text)
    date = re.search(r"\\date\{([^}]*)\}", text)
    body = text.split(r"\begin{document}", 1)[1]
    body = body.split(r"\end{document}", 1)[0]
    # Remove bibliography commands; references are rendered from the .bib.
    body = re.sub(r"\\bibliographystyle\{[^}]*\}", "", body)
    body = re.sub(r"\\nocite\{[^}]*\}", "", body)
    body = re.sub(r"\\bibliography\{[^}]*\}", "", body)
    body = re.sub(r"\\maketitle", "", body)
    blocks = []
    parts = re.split(r"(\\section\{[^}]*\}|\\subsection\{[^}]*\})", body)
    for part in parts:
        part = part.strip()
        if not part:
            continue
        m = re.match(r"\\section\{([^}]*)\}", part)
        if m:
            blocks.append(("section", clean(m.group(1))))
            continue
        m = re.match(r"\\subsection\{([^}]*)\}", part)
        if m:
            blocks.append(("subsection", clean(m.group(1))))
            continue
        for para in re.split(r"\n\s*\n", part):
            para = clean(para)
            if para:
                blocks.append(("para", para))
    return {
        "title": clean(title.group(1)) if title else "",
        "author": clean(author.group(1)) if author else "",
        "date": clean(date.group(1)) if date else "",
        "blocks": blocks,
    }


def parse_bib(path, keys):
    text = Path(path).read_text(encoding="utf-8")
    # Drop the Papis export header line if present.
    entries = {}
    for match in re.finditer(
        r"@(\w+)\{([^,]+),(.*?)\n\}", text, re.DOTALL
    ):
        key = match.group(2).strip()
        fields = {}
        for fm in re.finditer(r"(\w+)\s*=\s*\{([^{}]*)\}", match.group(3)):
            fields[fm.group(1)] = fm.group(2).strip()
        # Some values contain nested braces (abstracts); take them raw.
        entries[key] = fields
    out = []
    for key in keys:
        f = entries.get(key)
        if not f:
            continue
        authors = f.get("author", "")
        year = f.get("year", "")
        title = f.get("title", "")
        venue = f.get("journal") or f.get("booktitle") or ""
        doi = f.get("doi", "")
        line = f"{authors} ({year}). {title}. {venue}."
        if doi:
            line += f" DOI: {doi}."
        out.append(clean(line))
    return out


def cited_keys(tex_path):
    text = Path(tex_path).read_text(encoding="utf-8")
    m = re.search(r"\\nocite\{([^}]*)\}", text)
    if not m:
        return []
    return [k.strip() for k in m.group(1).split(",") if k.strip()]


def mc(pdf, w, h, text, **kw):
    pdf.multi_cell(w, h, text, new_x="LMARGIN", new_y="NEXT", **kw)


class Report(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tex")
    parser.add_argument("bib")
    parser.add_argument("output")
    args = parser.parse_args()

    doc = parse_tex(args.tex)
    keys = cited_keys(args.tex)
    refs = parse_bib(args.bib, keys)

    pdf = Report()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    mc(pdf, 0, 8, doc["title"])
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 11)
    if doc["author"]:
        mc(pdf, 0, 6, doc["author"])
    if doc["date"]:
        mc(pdf, 0, 6, doc["date"])
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 9)
    mc(pdf, 
        0, 5,
        "Rendered from the LaTeX source with fpdf2, not a TeX compile. "
        "Tectonic is installed but its bundle download times out from this VM, "
        "so no TeX engine can compile the file here. Content is the LaTeX "
        "source only; nothing was invented.",
    )
    pdf.ln(4)

    for kind, text in doc["blocks"]:
        if kind == "section":
            pdf.set_font("Helvetica", "B", 13)
            pdf.ln(4)
            mc(pdf, 0, 7, text)
            pdf.ln(1)
        elif kind == "subsection":
            pdf.set_font("Helvetica", "B", 11)
            pdf.ln(3)
            mc(pdf, 0, 6, text)
            pdf.ln(1)
        else:
            pdf.set_font("Helvetica", "", 10.5)
            mc(pdf, 0, 5.5, text)
            pdf.ln(2)

    if refs:
        pdf.set_font("Helvetica", "B", 13)
        pdf.ln(4)
        mc(pdf, 0, 7, "References")
        pdf.ln(1)
        pdf.set_font("Helvetica", "", 10)
        for i, ref in enumerate(refs, 1):
            mc(pdf, 0, 5.5, f"[{i}] {ref}")
            pdf.ln(2)

    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    pdf.output(args.output)
    print(f"Wrote {args.output} ({len(refs)} references, {pdf.pages_count} pages)")


if __name__ == "__main__":
    sys.exit(main())
