"""QR code in the top right corner that links to the sheet's own download."""
from urllib.parse import quote

from reportlab.graphics import renderPDF
from reportlab.graphics.barcode import qr
from reportlab.graphics.shapes import Drawing
from reportlab.lib.units import mm

BASE_ADDRESS = "https://github.com/TheGrimmClub/godot/raw/main/palastplan/"


def draw(sheet, file_name, right, top, size=24 * mm):
    widget = qr.QrCodeWidget(BASE_ADDRESS + quote(file_name))
    left, bottom, right_edge, top_edge = widget.getBounds()
    drawing = Drawing(size, size, transform=[size / (right_edge - left), 0, 0, size / (top_edge - bottom), 0, 0])
    drawing.add(widget)
    renderPDF.draw(drawing, sheet, right - size, top - size)


NOTICE = "© 2026 Andreas Felix Häberle (alias Felix Jakob Grimm)"
BOOK = "Zum Buch: „Godot für Anfänger – Baue den Palast deiner Träume!“"


def notice(sheet):
    """Book reference and copyright line at the bottom left of the page."""
    sheet.saveState()
    sheet.setFillGray(0.35)
    sheet.setFont("Helvetica", 8)
    sheet.drawString(16 * mm, 8.5 * mm, BOOK)
    sheet.drawString(16 * mm, 5 * mm, NOTICE)
    sheet.restoreState()
