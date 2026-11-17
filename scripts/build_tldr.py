"""Render docs/TLDR.md as a two-page PDF (docs/TLDR.pdf)."""
import pathlib, re
from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
md = (ROOT / "docs" / "TLDR.md").read_text(encoding="utf-8")
INK = HexColor("#1d2430")
st = {"t": ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=INK, spaceAfter=3),
      "s": ParagraphStyle("s", fontName="Helvetica-Oblique", fontSize=9, leading=11.5, textColor=HexColor("#6b7380"), spaceAfter=6),
      "h": ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=11.5, leading=14, textColor=HexColor("#d95f02"), spaceBefore=7, spaceAfter=3),
      "p": ParagraphStyle("p", fontName="Helvetica", fontSize=9.7, leading=13.1, textColor=INK, spaceAfter=4.2)}
flow = []
for block in re.split(r"\n\s*\n", md.strip()):
    block = block.strip()
    if block.startswith("# "):
        flow.append(Paragraph(block[2:], st["t"]))
    elif block.startswith("## "):
        flow.append(Paragraph(block[3:], st["h"]))
    elif block.startswith("!["):
        path = ROOT / "docs" / re.search(r"\((.*?)\)", block).group(1)
        w, h = PILImage.open(path).size
        flow += [Spacer(1, 3), Image(str(path), width=12.2 * cm, height=12.2 * cm * h / w), Spacer(1, 2)]
    elif block.startswith("*") and block.endswith("*") and not block.startswith("**"):
        flow.append(Paragraph(block.strip("*"), st["s"]))
    else:
        flow.append(Paragraph(re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", block), st["p"]))
out = ROOT / "docs" / "TLDR.pdf"
SimpleDocTemplate(str(out), pagesize=A4, leftMargin=1.9 * cm, rightMargin=1.9 * cm, topMargin=1.5 * cm, bottomMargin=1.4 * cm,
                  title="A more comfortable bra for larger breasts: plain-language summary").build(flow)
print("wrote", out)
