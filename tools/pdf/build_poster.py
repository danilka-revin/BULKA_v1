#!/usr/bin/env python3
"""Build the editable BULKA_v1 A2 poster SVG into a print-ready PDF."""
from __future__ import annotations

import importlib.util
import os
from pathlib import Path

from reportlab.lib.pagesizes import A2
from reportlab.pdfgen import canvas
from reportlab.graphics import renderPDF
from svglib.svglib import svg2rlg

ROOT = Path(__file__).resolve().parents[2]
POSTER_DIR = ROOT / "docs" / "poster"
SVG_PATH = POSTER_DIR / "BULKA_v1_A2_poster.svg"
PDF_PATH = POSTER_DIR / "BULKA_v1_A2_poster.pdf"


def register_svg_fonts() -> None:
    module_path = ROOT / "tools" / "pdf" / "md2pdf.py"
    spec = importlib.util.spec_from_file_location("bulka_md2pdf", module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Не удалось загрузить регистратор шрифтов PDF")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.register_fonts()


def main() -> None:
    register_svg_fonts()
    previous_cwd = Path.cwd()
    os.chdir(POSTER_DIR)
    try:
        # Keep docs/poster as the working directory through rendering so linked
        # images in the editable SVG resolve correctly inside the PDF.
        drawing = svg2rlg(SVG_PATH.name)
        if drawing is None or drawing.width <= 0 or drawing.height <= 0:
            raise RuntimeError(f"Не удалось разобрать постер: {SVG_PATH}")

        page_width, page_height = A2  # Portrait A2, 420 × 594 mm.
        scale = min(page_width / drawing.width, page_height / drawing.height)
        drawing.scale(scale, scale)
        drawing.width *= scale
        drawing.height *= scale
        x = (page_width - drawing.width) / 2
        y = (page_height - drawing.height) / 2

        pdf = canvas.Canvas(str(PDF_PATH), pagesize=A2, pageCompression=1)
        pdf.setTitle("BULKA_v1 — стендовый доклад, формат A2")
        pdf.setAuthor("Ревин Даниил; Лазарев Игорь")
        pdf.setSubject("Проект автономной мобильной платформы 4WIS/4WID")
        renderPDF.draw(drawing, pdf, x, y)
        pdf.showPage()
        pdf.save()
    finally:
        os.chdir(previous_cwd)
    print(f"Создан {PDF_PATH.relative_to(ROOT)} · A2 портрет · {PDF_PATH.stat().st_size:,} байт")


if __name__ == "__main__":
    main()
