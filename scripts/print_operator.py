#!/usr/bin/env python3
"""Render the supported operator Markdown page to exactly one A4 PDF.

Requires pandoc on PATH, reportlab, and DejaVu fonts.
"""
import argparse
import json
import os
from pathlib import Path
import subprocess
import tempfile
from xml.sax.saxutils import escape, quoteattr

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate


def inline(nodes):
    result = []
    for node in nodes:
        kind, content = node["t"], node.get("c")
        if kind == "Str":
            result.append(escape(content))
        elif kind in ("Space", "SoftBreak"):
            result.append(" ")
        elif kind == "Strong":
            result.append(f"<b>{inline(content)}</b>")
        elif kind == "Emph":
            result.append(f"<i>{inline(content)}</i>")
        elif kind == "Code":
            result.append(f'<font name="Mono">{escape(content[1])}</font>')
        elif kind == "Link":
            result.append(f'<link href={quoteattr(content[2][0])} color="#23558C">{inline(content[1])}</link>')
        else:
            raise ValueError(f"Unsupported inline Markdown: {kind}")
    return "".join(result)


def render(source, destination):
    font_dir = Path(os.environ.get("RXJS_DOCS_FONT_DIR", "/usr/share/fonts/truetype/dejavu"))
    for name, file in (
        ("Sans", "DejaVuSans.ttf"),
        ("Sans-Bold", "DejaVuSans-Bold.ttf"),
        ("Sans-Italic", "DejaVuSans-Oblique.ttf"),
        ("Mono", "DejaVuSansMono.ttf"),
    ):
        pdfmetrics.registerFont(TTFont(name, str(font_dir / file)))
    pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Italic")
    base = ParagraphStyle("Body", fontName="Sans", fontSize=10, leading=12, spaceAfter=3)
    title = ParagraphStyle("Title", parent=base, fontName="Sans-Bold", fontSize=17, leading=20, spaceAfter=6)
    heading = ParagraphStyle("Heading", parent=base, fontName="Sans-Bold", fontSize=11, leading=13, spaceBefore=7)
    bullet = ParagraphStyle("Bullet", parent=base, leftIndent=10, firstLineIndent=0, bulletIndent=0, spaceAfter=1)
    code = ParagraphStyle("Code", fontName="Mono", fontSize=9, leading=10.8, spaceBefore=2, spaceAfter=4, leftIndent=4)
    blocks = json.loads(subprocess.check_output(["pandoc", str(source), "-t", "json"], text=True))["blocks"]
    if len(blocks) < 3 or blocks[0]["t"] != "Header" or blocks[1]["t"] != "Header" or inline(blocks[1]["c"][2]) != "Behavior at a glance" or blocks[2]["t"] != "BulletList" or len(blocks[2]["c"]) != 10:
        raise ValueError("Begin with a title, Behavior at a glance, and exactly 10 overview bullets.")
    width = A4[0] - 30 * mm - 12  # default frame insets
    story = []
    for block in blocks:
        kind, content = block["t"], block["c"]
        if kind == "Header":
            story.append(Paragraph(inline(content[2]), title if content[0] == 1 else heading))
        elif kind in ("Para", "Plain"):
            story.append(Paragraph(inline(content), base))
        elif kind == "BulletList":
            for item in content:
                if len(item) != 1 or item[0]["t"] not in ("Plain", "Para"):
                    raise ValueError("Use concise single-paragraph bullets.")
                story.append(Paragraph(inline(item[0]["c"]), bullet, bulletText="•"))
        elif kind == "CodeBlock":
            for line in content[1].splitlines():
                if pdfmetrics.stringWidth(line, "Mono", 9) > width - code.leftIndent:
                    raise ValueError(f"Code/trace line exceeds A4 width: {line}")
            story.append(Preformatted(content[1], code))
        else:
            raise ValueError(f"Unsupported Markdown block: {kind}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as directory:
        candidate = Path(directory) / "page.pdf"
        doc = SimpleDocTemplate(str(candidate), pagesize=A4, leftMargin=15 * mm,
                                rightMargin=15 * mm, topMargin=15 * mm, bottomMargin=15 * mm)
        doc.build(story)
        if doc.page != 1:
            raise ValueError(f"{source} spans {doc.page} pages; shorten it rather than shrinking text.")
        destination.write_bytes(candidate.read_bytes())
    print(f"Verified one A4 page: {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    render(args.source, args.destination)
