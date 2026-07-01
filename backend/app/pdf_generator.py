"""
pdf_generator.py - PDF report generation using fpdf2.
Single-page layout — all sections fit on one A4 page.
"""
import io
import logging

import cv2
import numpy as np
from fpdf import FPDF, XPos, YPos
from PIL import Image

from app.config import IMAGE_SIZE
from app.preprocessing import draw_disease_contours, process_image
from app.schemas import ReportRequest
from app.utils import cleanup_temp_files, temp_file_path

logger = logging.getLogger(__name__)


def _safe(text: str) -> str:
    """Strip non-latin-1 characters for fpdf2 built-in font compatibility."""
    return text.encode("latin-1", errors="replace").decode("latin-1")


def _save_pipeline_images(image_bytes: bytes) -> tuple:
    pil = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    pil = pil.resize((IMAGE_SIZE, IMAGE_SIZE))
    raw_rgb = np.array(pil)
    processed_rgb = process_image(raw_rgb)
    contour_rgb = draw_disease_contours(raw_rgb, processed_rgb)

    raw_p = temp_file_path(".jpg")
    mask_p = temp_file_path(".jpg")
    cont_p = temp_file_path(".jpg")
    cv2.imwrite(str(raw_p), cv2.cvtColor(raw_rgb, cv2.COLOR_RGB2BGR))
    cv2.imwrite(str(mask_p), cv2.cvtColor(processed_rgb, cv2.COLOR_RGB2BGR))
    cv2.imwrite(str(cont_p), cv2.cvtColor(contour_rgb, cv2.COLOR_RGB2BGR))
    return raw_p, mask_p, cont_p


def generate_pdf(report: ReportRequest, image_bytes: bytes) -> bytes:
    raw_p, mask_p, cont_p = _save_pipeline_images(image_bytes)
    try:
        pdf = FPDF(format="A4")
        pdf.set_auto_page_break(auto=True, margin=10)
        pdf.set_margins(12, 12, 12)
        pdf.add_page()

        # usable width inside margins
        pw = pdf.w - pdf.l_margin - pdf.r_margin  # ~186 mm on A4

        # ── HEADER ────────────────────────────────────────────────────────────
        pdf.set_font("Helvetica", "B", 20)
        pdf.set_text_color(34, 139, 34)
        pdf.cell(pw, 9, text="AgriVision AI",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")

        pdf.set_font("Helvetica", "I", 10)
        pdf.set_text_color(100, 100, 100)
        pdf.cell(pw, 5, text="Automated Botanical Diagnostic Report",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")

        pdf.set_draw_color(34, 139, 34)
        pdf.line(pdf.l_margin, pdf.get_y(), pdf.l_margin + pw, pdf.get_y())
        pdf.ln(3)

        # ── SECTION 1: SAMPLE INFO ────────────────────────────────────────────
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(pw, 7, text="1. Sample Information",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        lw, vw, rh = 42, pw - 42, 7

        def info_row(label: str, value: str) -> None:
            pdf.set_fill_color(240, 240, 240)
            pdf.set_font("Helvetica", "B", 9)
            pdf.set_text_color(0, 0, 0)
            pdf.cell(lw, rh, text=_safe(f" {label}"), border=1, fill=True)
            pdf.set_font("Helvetica", "", 9)
            # Truncate long filenames so they don't overflow
            val = _safe(value)
            pdf.cell(vw, rh, text=f" {val[:70]}{'...' if len(val) > 70 else ''}",
                     border=1, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        info_row("File Analyzed:", report.filename)
        info_row("Analysis Mode:", "CNN + Dual-Stream IP Pipeline")
        info_row("Processing Time:", f"{report.inference_time_ms:.2f} ms")
        pdf.ln(3)

        # ── SECTION 2: IMAGE PIPELINE — compact 40 mm images ─────────────────
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(pw, 7, text="2. Image Processing (IP) Pipeline",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        iw = 40          # image width mm
        gap = (pw - 3 * iw) / 2
        yi = pdf.get_y()
        pdf.image(str(raw_p),  x=pdf.l_margin,                y=yi, w=iw)
        pdf.image(str(mask_p), x=pdf.l_margin + iw + gap,     y=yi, w=iw)
        pdf.image(str(cont_p), x=pdf.l_margin + 2*(iw + gap), y=yi, w=iw)

        pdf.set_y(yi + iw + 2)   # move cursor below images
        cw = pw / 3

        pdf.set_font("Helvetica", "B", 8)
        pdf.set_text_color(0, 0, 0)
        for cap in ("Raw Input Image", "HSV Isolation Mask", "Feature Contour Map"):
            pdf.cell(cw, 4, text=cap, align="C")
        pdf.ln(4)

        pdf.set_font("Helvetica", "", 7)
        pdf.set_text_color(120, 120, 120)
        for sub in ("Standard RGB Capture", "Background Removed", "Necrosis Highlighted"):
            pdf.cell(cw, 4, text=sub, align="C")
        pdf.ln(4)

        # ── SECTION 3: DIAGNOSTIC RESULTS ────────────────────────────────────
        pdf.set_text_color(0, 0, 0)
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(pw, 7, text="3. Diagnostic Results",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        bw = (pw - 8) / 2   # two boxes + 8 mm gap

        # Header boxes
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_fill_color(230, 240, 255)
        pdf.cell(bw, 7, text=" PRIMARY AI DIAGNOSIS", border=1, fill=True)
        pdf.cell(8, 7, text="")
        pdf.set_fill_color(255, 230, 230)
        pdf.cell(bw, 7, text=" CALCULATED IP SEVERITY", border=1, fill=True,
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Value boxes
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(0, 0, 0)
        pdf.cell(bw, 8, text=_safe(f" {report.display_name}"), border="LR")
        pdf.cell(8, 8, text="")

        sev = report.severity
        if sev > 25:
            pdf.set_text_color(200, 0, 0)
        elif sev > 10:
            pdf.set_text_color(200, 100, 0)
        else:
            pdf.set_text_color(34, 139, 34)
        pdf.cell(bw, 8, text=f" {sev:.1f}% Affected Area", border="LR",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        # Sub-stat row
        pdf.set_text_color(100, 100, 100)
        pdf.set_font("Helvetica", "", 8)
        pdf.cell(bw, 5,
                 text=_safe(f"  Confidence: {report.confidence:.1f}% | Model: EfficientNet"),
                 border="LRB")
        pdf.cell(8, 5, text="")
        pdf.cell(bw, 5, text="  Based on Edge/Mask pixel ratio", border="LRB",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(3)

        # ── SECTION 4: DESCRIPTION ────────────────────────────────────────────
        pdf.set_text_color(0, 0, 0)
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(pw, 6, text="4. Disease Description",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", "", 9)
        pdf.multi_cell(pw, 5, text=_safe(report.description))
        pdf.ln(2)

        # ── SECTION 5: ACTION PLAN ────────────────────────────────────────────
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(pw, 6, text="5. Action Plan / Recommendations",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", "", 9)
        for point in report.treatment:
            pdf.multi_cell(pw, 5, text=_safe(f"  * {point}"))
        pdf.ln(2)

        # ── SECTION 6: PREVENTION ─────────────────────────────────────────────
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(pw, 6, text="6. Prevention",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", "", 9)
        pdf.multi_cell(pw, 5, text=_safe(report.prevention))
        pdf.ln(2)

        # ── SECTION 7: TOP 3 ──────────────────────────────────────────────────
        pdf.set_font("Helvetica", "B", 10)
        pdf.cell(pw, 6, text="7. Top 3 Predictions",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.set_font("Helvetica", "", 9)
        medals = ["1.", "2.", "3."]
        for i, p in enumerate(report.top_3):
            pdf.cell(pw, 5,
                     text=_safe(f"  {medals[i]} {p.display_name}  -  {p.confidence:.1f}%"),
                     new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(4)

        # ── FOOTER ────────────────────────────────────────────────────────────
        pdf.set_font("Helvetica", "I", 7)
        pdf.set_text_color(160, 160, 160)
        pdf.cell(pw, 4,
                 text="Generated automatically by AgriVision IP & Deep Learning Pipeline.",
                 new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        return bytes(pdf.output())
    finally:
        cleanup_temp_files(raw_p, mask_p, cont_p)
