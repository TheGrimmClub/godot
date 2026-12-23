from urllib.parse import quote

from reportlab.graphics import renderPDF
from reportlab.graphics.barcode import qr
from reportlab.graphics.shapes import Drawing
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

import download_code

download_address = "https://github.com/TheGrimmClub/godot/raw/main/palastplan/AB02__Palast_16_Räume.pdf"
page_width, page_height = A4
margin = 16 * mm
content_width = page_width - 2 * margin
sheet = canvas.Canvas("AB02__Palast_16_Räume.pdf", pagesize=A4)
sheet.setTitle("AB02" + " – Mein Palastplan")

top = page_height - margin
sheet.setFont("Helvetica-Bold", 20)
sheet.drawString(margin, top - 6 * mm, "AB02" + " – Mein Palastplan")
sheet.setFont("Helvetica", 11)
for number, text in enumerate((
        "1. Schreibe in jeden Durchgang, den Du willst, seine Nummer.",
        "2. Zeichne Portale ein. Ein Stern * heißt: Auch Gegner dürfen durch.",
        "3. Trage die Nummern unten in die Tabelle ein.",
        "    Mache ein X, wo Du nichts bauen willst.",
        "Streiche Räume durch, die Du nicht brauchst.")):
    sheet.drawString(margin, top - (13 + 5 * number) * mm, text)
sheet.drawString(margin, top - 40 * mm, "Name: ______________________")

# map
room_width, room_height = 30 * mm, 24 * mm
map_left = margin
map_top = top - 46 * mm
map_bottom = map_top - 4 * room_height
sheet.setLineWidth(1.5)
for line in range(5):
    sheet.line(map_left + line * room_width, map_bottom, map_left + line * room_width, map_top)
    sheet.line(map_left, map_bottom + line * room_height, map_left + 4 * room_width, map_bottom + line * room_height)
sheet.setFont("Helvetica-Bold", 28)
for column in range(4):
    for row in range(4):
        sheet.drawCentredString(map_left + (column + 0.5) * room_width, map_top - (row + 0.5) * room_height - 4 * mm, format(row * 4 + column, "X"))
sheet.setLineWidth(0.8)
sheet.setDash(3, 2)
sheet.setFillGray(1)
for line in (1, 2, 3):
    for index in range(4):
        for x, y in ((map_left + line * room_width, map_bottom + (index + 0.5) * room_height),
                     (map_left + (index + 0.5) * room_width, map_bottom + line * room_height)):
            sheet.rect(x - 8 * mm, y - 4.5 * mm, 16 * mm, 9 * mm, stroke=1, fill=1)
sheet.setDash()
sheet.setFillGray(0)
sheet.setFont("Helvetica", 11)

# note lines beside the map
notes_left = map_left + 4 * room_width + 6 * mm
sheet.setFont("Helvetica-Bold", 11)
sheet.drawString(notes_left, map_top - 4 * mm, "Notizen")
sheet.setLineWidth(0.4)
sheet.setStrokeGray(0.5)
line_y = map_top - 13 * mm
while line_y >= map_bottom - 0.1:
    sheet.line(notes_left, line_y, page_width - margin, line_y)
    line_y -= (4 * room_height - 13 * mm) / 9
sheet.setStrokeGray(0)
sheet.setLineWidth(0.8)

# table
cell_width, cell_height = (content_width - 10 * mm) / 16, 6.8 * mm
grid_left = margin + 10 * mm
grid_top = map_bottom - 15 * mm
sheet.setFont("Helvetica-Bold", 11)
sheet.drawCentredString(grid_left + 8 * cell_width, grid_top + 7 * mm, "nach Raum")
sheet.saveState()
sheet.translate(margin, grid_top - 8 * cell_height)
sheet.rotate(90)
sheet.drawCentredString(0, 0, "von Raum")
sheet.restoreState()
for index in range(16):
    sheet.drawCentredString(grid_left + (index + 0.5) * cell_width, grid_top + 2 * mm, format(index, "X"))
    sheet.drawCentredString(margin + 6 * mm, grid_top - (index + 0.5) * cell_height - 1.5 * mm, format(index, "X"))
    sheet.setFillGray(0.8)
    sheet.rect(grid_left + index * cell_width, grid_top - (index + 1) * cell_height, cell_width, cell_height, stroke=0, fill=1)
    sheet.setFillGray(0)
for line in range(17):
    sheet.line(grid_left + line * cell_width, grid_top - 16 * cell_height, grid_left + line * cell_width, grid_top)
    sheet.line(grid_left, grid_top - line * cell_height, grid_left + 16 * cell_width, grid_top - line * cell_height)

# QR code beside the table
size = 32 * mm
left_edge = margin + content_width - size
bottom_edge = top - size - 3 * mm
widget = qr.QrCodeWidget(quote(download_address, safe=":/"))
x0, y0, x1, y1 = widget.getBounds()
drawing = Drawing(size, size, transform=[size / (x1 - x0), 0, 0, size / (y1 - y0), 0, 0])
drawing.add(widget)
renderPDF.draw(drawing, sheet, left_edge, bottom_edge)
sheet.setFont("Helvetica-Bold", 11)
sheet.drawCentredString(left_edge + size / 2, bottom_edge + size + 1 * mm, "Zum Ausdrucken")
sheet.setFont("Helvetica", 8)
download_code.notice(sheet)
sheet.save()
