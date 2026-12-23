import argparse

from reportlab.graphics import renderPDF
from reportlab.graphics.barcode import qr
from reportlab.graphics.shapes import Drawing
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

import download_code

parser = argparse.ArgumentParser()
parser.add_argument("--blank", action="store_true", help="leave out all examples")
parser.add_argument("--download-address", help="web address to print as a QR code")
options = parser.parse_args()
blank = options.blank

page_width, page_height = A4
margin = 18 * mm
content_width = page_width - 2 * margin
sheet = canvas.Canvas("AB06__Palast_16_Räume_zum_Ausfüllen.pdf" if blank else "AB05__Palast_16_Räume_mit_Beispiel.pdf", pagesize=A4)
sheet.setTitle(("AB06" if blank else "AB05") + " – Mein Palastplan")

top = page_height - margin
download_file = "AB06__Palast_16_Räume_zum_Ausfüllen.pdf" if blank else "AB05__Palast_16_Räume_mit_Beispiel.pdf"
sheet.setFont("Helvetica-Bold", 20)
sheet.drawString(margin, top - 6 * mm, ("AB06" if blank else "AB05") + " – Mein Palastplan")
sheet.setFont("Helvetica", 11)
sheet.drawRightString(page_width - margin - 27 * mm, top - 6 * mm, "Name: ______________________")
sheet.drawString(margin, top - 14 * mm, "1. Schreibe in jeden Durchgang, den Du willst, seine Zahlen und zeichne Portale ein.")
sheet.drawString(margin, top - 19.5 * mm, "2. Plane sie auf Seite 2." + ("" if blank else " Beispiel: 01 verbindet Raum 0 und Raum 1."))

# map: 3 x 3 rooms sharing walls
room_width, room_height = content_width / 4, 50 * mm
map_top = top - 25 * mm
map_bottom = map_top - 4 * room_height
sheet.setFillGray(0.75)
for column in range(3 * 11 + 1):
    for row in range(3 * 10 + 1):
        sheet.circle(margin + column * content_width / 33, map_bottom + row * 4 * room_height / 30, 0.25 * mm, stroke=0, fill=1)
sheet.setLineWidth(1.8)
for line in range(5):
    sheet.line(margin + line * room_width, map_bottom, margin + line * room_width, map_top)
    sheet.line(margin, map_bottom + line * room_height, page_width - margin, map_bottom + line * room_height)
sheet.setLineWidth(0.8)
sheet.setFillGray(0)
sheet.setFont("Helvetica-Bold", 40)
for column in range(4):
    for row in range(4):
        sheet.drawCentredString(margin + (column + 0.5) * room_width, map_top - (row + 0.5) * room_height - 40 * 0.718 / 2, format(row * 4 + column, "X"))
sheet.setFont("Helvetica", 11)

# possible passageways: one on each of the 12 inner walls
door_width, door_height = 20 * mm, 13 * mm  # room for a two-digit number
sheet.setDash(3, 2)
sheet.setLineWidth(1)
sheet.setFillGray(1)
for line in (1, 2, 3):
    for index in range(4):
        for center_x, center_y in ((margin + line * room_width, map_bottom + (index + 0.5) * room_height),
                                   (margin + (index + 0.5) * room_width, map_bottom + line * room_height)):
            sheet.rect(center_x - door_width / 2, center_y - door_height / 2, door_width, door_height, stroke=1, fill=1)
sheet.setDash()
sheet.setFillGray(0)

if not blank:
    # example: passageways 12 (rooms 1 and 2) and 14 (rooms 1 and 4)
    sheet.setFont("Helvetica-Oblique", 20)
    sheet.drawCentredString(margin + room_width, map_top - room_height / 2 - 2.5 * mm, "01")
    sheet.drawCentredString(margin + room_width / 2, map_top - room_height - 2.5 * mm, "04")
    # example: passageway between rooms 1 and 5 is not used
    cross_x, cross_y, cross_size = margin + 1.5 * room_width, map_top - room_height, 4 * mm
    sheet.setLineWidth(1.5)
    sheet.line(cross_x - cross_size, cross_y - cross_size, cross_x + cross_size, cross_y + cross_size)
    sheet.line(cross_x - cross_size, cross_y + cross_size, cross_x + cross_size, cross_y - cross_size)
    sheet.setLineWidth(0.8)
sheet.setFont("Helvetica", 11)

# legend
legend_y = map_bottom - 9 * mm
sheet.drawString(margin, legend_y, "Möglicher Durchgang:")
sheet.setDash(3, 2)
sheet.rect(margin + 41 * mm, legend_y - 0.5 * mm, 10 * mm, 3.5 * mm)
sheet.setDash()
sheet.drawString(margin + 60 * mm, legend_y, "Portal:")
sheet.circle(margin + 79 * mm, legend_y + 1.3 * mm, 3 * mm)
sheet.drawCentredString(margin + 79 * mm, legend_y, "A")
sheet.drawString(margin, legend_y - 7 * mm, "Gleicher Buchstabe: Die Portale gehören zusammen. Stern *: Auch Gegner dürfen durch.")
sheet.drawString(margin, legend_y - 14 * mm, "X im Durchgang: Hier baue ich keine Tür.")
sheet.drawString(margin, legend_y - 21 * mm, "Die Räume sind hexadezimal gezählt: 0 bis 9, dann A bis F.")
sheet.drawString(margin, legend_y - 28 * mm, "Du musst nicht alle Räume benutzen. Streiche Räume durch, die Du nicht brauchst.")
download_code.draw(sheet, download_file, page_width - margin, page_height - 8 * mm)
download_code.notice(sheet)
sheet.showPage()

# page 2: table from room (rows) to room (columns)
sheet.setFont("Helvetica-Bold", 20)
sheet.drawString(margin, top - 6 * mm, ("AB06" if blank else "AB05") + " – Meine Türen und Portale")
sheet.setFont("Helvetica", 11)
sheet.drawString(margin, top - 15 * mm, "Von welchem Raum (links) kommst Du in welchen Raum (oben)?")
sheet.drawString(margin, top - 21 * mm, "Schreibe die Nummer der Tür oder des Portals in das Feld.")
sheet.drawString(margin, top - 27 * mm, "Mache ein X, wenn Du dort nichts bauen willst.")
label_size = 12 * mm
cell = (content_width - label_size) / 16
grid_left = margin + label_size
grid_top = top - 46 * mm
grid_bottom = grid_top - 16 * cell
sheet.setFont("Helvetica-Bold", 11)
sheet.drawCentredString(grid_left + 8 * cell, grid_top + 9 * mm, "nach Raum")
sheet.saveState()
sheet.translate(margin - 3 * mm, grid_top - 8 * cell)
sheet.rotate(90)
sheet.drawCentredString(0, 0, "von Raum")
sheet.restoreState()
for index in range(16):
    sheet.drawCentredString(grid_left + (index + 0.5) * cell, grid_top + 2.5 * mm, format(index, "X"))
    sheet.drawCentredString(margin + label_size / 2 + 2 * mm, grid_top - (index + 0.5) * cell - 1.5 * mm, format(index, "X"))
    sheet.setFillGray(0.8)
    sheet.rect(grid_left + index * cell, grid_top - (index + 1) * cell, cell, cell, stroke=0, fill=1)
    sheet.setFillGray(0)
for line in range(17):
    sheet.line(grid_left + line * cell, grid_bottom, grid_left + line * cell, grid_top)
    sheet.line(grid_left, grid_bottom + line * cell, grid_left + 16 * cell, grid_bottom + line * cell)
if not blank:
    # example entries, in both directions: passage number, or X where no door gets built
    for (from_room, to_room), entry in (((0, 1), "01"), ((1, 0), "01"), ((0, 4), "04"), ((4, 0), "04"), ((1, 5), "X"), ((5, 1), "X")):
        sheet.setFont("Helvetica" if entry == "X" else "Helvetica-Oblique", 11)
        sheet.drawCentredString(grid_left + (to_room + 0.5) * cell, grid_top - (from_room + 0.5) * cell - 4, entry)
    sheet.setFont("Helvetica", 11)
    sheet.drawString(margin, grid_bottom - 9 * mm, "Beispiel: 01 und 04 sind Durchgänge, die gebaut werden.")
    sheet.drawString(margin, grid_bottom - 15 * mm, "Zwischen Raum 1 und 5 steht ein X: Hier wird keine Tür gebaut.")
if options.download_address:  # QR code at the bottom right of page 2
    widget = qr.QrCodeWidget(options.download_address)
    left, bottom, right, top_edge = widget.getBounds()
    size = 30 * mm
    drawing = Drawing(size, size, transform=[size / (right - left), 0, 0, size / (top_edge - bottom), 0, 0])
    drawing.add(widget)
    renderPDF.draw(drawing, sheet, page_width - margin - size, margin)
    sheet.drawRightString(page_width - margin - size - 3 * mm, margin + size / 2, "Blatt herunterladen:")
download_code.draw(sheet, download_file, page_width - margin, page_height - 8 * mm)
download_code.notice(sheet)
sheet.save()

