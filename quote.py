"""Logica de calcul a ofertei și generarea PDF-ului."""

import io
import os
from datetime import date

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    SimpleDocTemplate,
    Table,
    TableStyle,
    Paragraph,
    Spacer,
)
from reportlab.graphics.shapes import Drawing, Rect, String

from products import get_product

# Fonturi Unicode (DejaVu) bundle-uite pentru suport diacritice românești (ă,â,î,ș,ț).
# Font-urile Helvetica implicite din reportlab nu conțin aceste caractere.
_FONTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")


def _register_fonts():
    """Înregistrează fonturile DejaVu; revine la Helvetica dacă lipsesc."""
    regular = os.path.join(_FONTS_DIR, "DejaVuSans.ttf")
    bold = os.path.join(_FONTS_DIR, "DejaVuSans-Bold.ttf")
    if os.path.exists(regular) and os.path.exists(bold):
        pdfmetrics.registerFont(TTFont("DejaVu", regular))
        pdfmetrics.registerFont(TTFont("DejaVu-Bold", bold))
        pdfmetrics.registerFontFamily(
            "DejaVu", normal="DejaVu", bold="DejaVu-Bold"
        )
        return "DejaVu", "DejaVu-Bold"
    return "Helvetica", "Helvetica-Bold"


FONT_REGULAR, FONT_BOLD = _register_fonts()


def build_quote(client_name, items, vat_rate):
    """Construiește structura ofertei pornind de la datele din formular.

    ``items`` este o listă de dict-uri cu ``product_id`` și ``quantity``.
    Returnează un dict cu liniile ofertei și totalurile calculate.
    """
    lines = []
    subtotal = 0.0

    for item in items:
        product = get_product(item["product_id"])
        if product is None:
            continue
        quantity = item["quantity"]
        if quantity <= 0:
            continue
        line_total = product["price"] * quantity
        subtotal += line_total
        lines.append(
            {
                "name": product["name"],
                "unit": product["unit"],
                "unit_price": product["price"],
                "quantity": quantity,
                "line_total": line_total,
            }
        )

    vat_amount = subtotal * (vat_rate / 100.0)
    total = subtotal + vat_amount

    return {
        "client_name": client_name.strip() or "Client necompletat",
        "lines": lines,
        "subtotal": round(subtotal, 2),
        "vat_rate": vat_rate,
        "vat_amount": round(vat_amount, 2),
        "total": round(total, 2),
    }


def _fmt(value):
    """Formatează un număr ca sumă în RON, cu separator de mii."""
    return f"{value:,.2f}".replace(",", " ") + " RON"


def _logo_placeholder():
    """Creează un logo placeholder desenat vectorial (fără fișier extern)."""
    width, height = 45 * mm, 18 * mm
    drawing = Drawing(width, height)
    drawing.add(
        Rect(0, 0, width, height, rx=4, ry=4,
             fillColor=colors.HexColor("#2563eb"), strokeColor=None)
    )
    drawing.add(
        String(width / 2, height / 2 - 5, "LOGO",
                fontName=FONT_BOLD, fontSize=16,
                fillColor=colors.white, textAnchor="middle")
    )
    return drawing


def generate_pdf(quote, header_text, footer_text):
    """Generează PDF-ul ofertei și îl returnează ca ``io.BytesIO``.

    ``header_text`` și ``footer_text`` sunt editabile din formular.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        topMargin=18 * mm,
        bottomMargin=22 * mm,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        title="Ofertă",
    )

    styles = getSampleStyleSheet()
    header_style = ParagraphStyle(
        "HeaderText", parent=styles["Normal"], fontName=FONT_REGULAR, fontSize=9,
        textColor=colors.HexColor("#374151"), leading=12,
    )
    title_style = ParagraphStyle(
        "QuoteTitle", parent=styles["Heading1"], fontName=FONT_BOLD, fontSize=20,
        textColor=colors.HexColor("#111827"),
    )
    meta_style = ParagraphStyle(
        "Meta", parent=styles["Normal"], fontName=FONT_REGULAR, fontSize=10,
        textColor=colors.HexColor("#374151"), leading=15,
    )

    elements = []

    # Antet: logo placeholder + text header editabil, pe același rând.
    header_para = Paragraph(header_text.replace("\n", "<br/>"), header_style)
    header_row = Table(
        [[_logo_placeholder(), header_para]],
        colWidths=[50 * mm, None],
    )
    header_row.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("ALIGN", (1, 0), (1, 0), "RIGHT"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )
    elements.append(header_row)
    elements.append(Spacer(1, 10 * mm))

    elements.append(Paragraph("OFERTĂ DE PREȚ", title_style))
    elements.append(Spacer(1, 4 * mm))
    elements.append(
        Paragraph(
            f"<b>Client:</b> {quote['client_name']}<br/>"
            f"<b>Data:</b> {date.today().strftime('%d.%m.%Y')}",
            meta_style,
        )
    )
    elements.append(Spacer(1, 6 * mm))

    # Tabelul cu liniile ofertei.
    table_data = [["#", "Produs / Serviciu", "U.M.", "Cant.", "Preț unitar", "Total"]]
    for idx, line in enumerate(quote["lines"], start=1):
        table_data.append(
            [
                str(idx),
                line["name"],
                line["unit"],
                f"{line['quantity']:g}",
                _fmt(line["unit_price"]),
                _fmt(line["line_total"]),
            ]
        )

    if not quote["lines"]:
        table_data.append(["", "Nicio linie selectată", "", "", "", ""])

    table = Table(
        table_data,
        colWidths=[10 * mm, None, 18 * mm, 16 * mm, 30 * mm, 32 * mm],
        repeatRows=1,
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2563eb")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, -1), FONT_REGULAR),
                ("FONTNAME", (0, 0), (-1, 0), FONT_BOLD),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("ALIGN", (0, 0), (0, -1), "CENTER"),
                ("ALIGN", (3, 0), (-1, -1), "RIGHT"),
                ("ALIGN", (2, 0), (2, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1),
                 [colors.white, colors.HexColor("#f3f4f6")]),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d1d5db")),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    elements.append(table)
    elements.append(Spacer(1, 6 * mm))

    # Tabelul de totaluri, aliniat la dreapta.
    totals_data = [
        ["Subtotal (fără TVA):", _fmt(quote["subtotal"])],
        [f"TVA ({quote['vat_rate']:g}%):", _fmt(quote["vat_amount"])],
        ["TOTAL de plată:", _fmt(quote["total"])],
    ]
    totals = Table(totals_data, colWidths=[45 * mm, 35 * mm], hAlign="RIGHT")
    totals.setStyle(
        TableStyle(
            [
                ("FONTNAME", (0, 0), (-1, -1), FONT_REGULAR),
                ("FONTSIZE", (0, 0), (-1, -1), 10),
                ("ALIGN", (1, 0), (1, -1), "RIGHT"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LINEABOVE", (0, 2), (-1, 2), 1, colors.HexColor("#111827")),
                ("FONTNAME", (0, 2), (-1, 2), FONT_BOLD),
                ("FONTSIZE", (0, 2), (-1, 2), 12),
                ("TEXTCOLOR", (0, 2), (-1, 2), colors.HexColor("#2563eb")),
            ]
        )
    )
    elements.append(totals)

    # Footer editabil, desenat pe fiecare pagină.
    def draw_footer(canvas, doc_ref):
        canvas.saveState()
        canvas.setStrokeColor(colors.HexColor("#d1d5db"))
        canvas.line(18 * mm, 16 * mm, A4[0] - 18 * mm, 16 * mm)
        canvas.setFont(FONT_REGULAR, 8)
        canvas.setFillColor(colors.HexColor("#6b7280"))
        text_object = canvas.beginText(18 * mm, 11 * mm)
        for footer_line in footer_text.split("\n"):
            text_object.textLine(footer_line)
        canvas.drawText(text_object)
        canvas.drawRightString(
            A4[0] - 18 * mm, 11 * mm, f"Pagina {doc_ref.page}"
        )
        canvas.restoreState()

    doc.build(elements, onFirstPage=draw_footer, onLaterPages=draw_footer)
    buffer.seek(0)
    return buffer
