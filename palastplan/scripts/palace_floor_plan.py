from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

import download_code

page_width, page_height = A4
margin = 16 * mm
square = 14 * mm
columns, rows = 12, 12
basic_room = 3  # squares per side
grid_left = (page_width - columns * square) / 2
top = page_height - margin
grid_top = top - 27 * mm
sheet = canvas.Canvas("AB07__Grundriss_mit_Stockwerken.pdf", pagesize=A4)
identifier = "AB07"
download_file = "AB07__Grundriss_mit_Stockwerken.pdf"
sheet.setTitle(identifier + " – Mein Palastplan")


def point(column, row):
    return grid_left + column * square, grid_top - row * square


def room(column, row, width, height, number):
    x, y = point(column, row + height)
    sheet.setLineWidth(3)
    sheet.rect(x, y, width * square, height * square, stroke=1, fill=0)
    sheet.setFont("Helvetica-Bold", 22)
    sheet.drawString(x + 4 * mm, y + height * square - 9 * mm, str(number))


def door(column, row, vertical):
    x, y = point(column, row)
    door_width, door_height = (4 * mm, 9 * mm) if vertical else (9 * mm, 4 * mm)
    sheet.setLineWidth(1)
    sheet.setFillGray(1)
    sheet.rect(x - door_width / 2, y - door_height / 2, door_width, door_height, stroke=1, fill=1)
    sheet.setFillGray(0)


def portal(column, row, name):
    x, y = point(column, row)
    sheet.setLineWidth(1.5)
    sheet.setFillGray(1)
    arch = sheet.beginPath()
    arch.arc(x - 5 * mm, y - 18 * mm, x + 5 * mm, y + 6 * mm, startAng=0, extent=180)
    arch.close()
    sheet.drawPath(arch, stroke=1, fill=1)
    sheet.line(x - 7 * mm, y - 6 * mm, x + 7 * mm, y - 6 * mm)
    sheet.setFillGray(0)
    sheet.setFont("Helvetica-Bold", 11)
    sheet.drawCentredString(x, y - 3 * mm, name)


def step_symbol(x, y):
    # x, y is the centre; three steps, as in the graph
    path = sheet.beginPath()
    path.moveTo(x - 4.5 * mm, y - 4 * mm)
    for step in range(3):
        path.lineTo(x + (-4.5 + step * 3) * mm, y + (-4 + (step + 1) * 2.7) * mm)
        path.lineTo(x + (-4.5 + (step + 1) * 3) * mm, y + (-4 + (step + 1) * 2.7) * mm)
    path.lineTo(x + 4.5 * mm, y - 4 * mm)
    path.close()
    sheet.setLineWidth(1.5)
    sheet.setFillGray(1)
    sheet.drawPath(path, stroke=1, fill=1)
    sheet.setFillGray(0)


def stairs():
    sheet.setLineWidth(1)
    for step in range(7):
        sheet.line(*point(5.15, 3.1 + step * 0.35), *point(5.85, 3.1 + step * 0.35))
    sheet.setFont("Helvetica", 8)
    sheet.drawCentredString(point(5.5, 6)[0], point(5.5, 6)[1] + 5 * mm, "Treppe")
    sheet.drawCentredString(point(5.5, 6)[0], point(5.5, 6)[1] + 2 * mm, "hoch")


def stair_room(column, row, height, number):
    # a staircase is a narrow room of its own, one square wide
    room(column, row, 1, height, number)
    sheet.setLineWidth(1)
    for step in range(int((height - 1) / 0.35)):
        y = row + 0.9 + step * 0.35
        sheet.line(*point(column + 0.15, y), *point(column + 0.85, y))


def floor_page(floor):  # "ground", "upper", "tower" or None for the blank page
    sheet.setFont("Helvetica-Bold", 20)
    sheet.drawString(margin, top - 6 * mm, identifier + " – Mein Palastplan")
    sheet.setFont("Helvetica", 11)
    sheet.drawRightString(page_width - margin - 27 * mm, top - 6 * mm, "Name: ______________________")
    x = margin
    sheet.drawString(x, top - 14 * mm, "Stockwerk:")
    for offset, label, chosen in ((24, "Erdgeschoss", floor == "ground"), (55, "Obergeschoss", floor == "upper"), (88, "Turm", floor == "tower")):
        sheet.setLineWidth(0.8)
        sheet.rect(x + offset * mm, top - 14.5 * mm, 4 * mm, 4 * mm)
        if chosen:
            sheet.drawString(x + offset * mm + 0.8 * mm, top - 13.7 * mm, "X")
        sheet.drawString(x + (offset + 6) * mm, top - 14 * mm, label)
    sheet.drawString(x, top - 21 * mm, "Zeichne Räume entlang der Linien. Ein einfacher Raum ist 3 x 3 Kästchen groß.")

    sheet.setStrokeGray(0.75)
    sheet.setLineWidth(0.5)
    for column in range(columns + 1):
        sheet.line(*point(column, 0), *point(column, rows))
    for row in range(rows + 1):
        sheet.line(*point(0, row), *point(columns, row))
    sheet.setStrokeGray(0.6)
    sheet.setLineWidth(2)
    for column in range(0, columns + 1, basic_room):
        sheet.line(*point(column, 0), *point(column, rows))
    for row in range(0, rows + 1, basic_room):
        sheet.line(*point(0, row), *point(columns, row))
    sheet.setStrokeGray(0)

    if floor == "ground":
        room(0, 0, 3, 3, 1)              # basic room
        room(3, 1, 6, 1, 2)              # long hallway
        room(9, 0, 3, 3, 3)              # basic room
        room(5, 2, 1, 4, 4)              # staircase
        stairs()
        door(3, 1.5, vertical=True)
        door(9, 1.5, vertical=True)
        door(5.5, 2, vertical=False)
        portal(1.5, 1.5, "A")
        portal(10.5, 1.5, "B*")

    if floor == "upper":
        room(0, 0, 12, 2, 5)             # one very long room
        portal(1.5, 1.5, "A")            # same places as on the ground floor
        portal(10.5, 1.5, "B*")
        stair_room(5, 3, 3, 4)           # upper end of staircase 4
        room(6, 3, 3, 3, 6)
        stair_room(9, 3, 3, 7)           # staircase 7 leads on into the tower
        door(6, 5.4, vertical=True)
        door(9, 3.6, vertical=True)
    if floor == "tower":
        room(6, 3, 3, 3, 8)              # the tower room
        stair_room(9, 3, 3, 7)           # upper end of staircase 7
        door(9, 5.4, vertical=True)

    legend_y = grid_top - rows * square - 7 * mm
    sheet.setFont("Helvetica", 11)
    sheet.setLineWidth(1)
    sheet.drawString(margin, legend_y, "Tür:")
    sheet.rect(margin + 9 * mm, legend_y - 0.5 * mm, 9 * mm, 4 * mm)
    sheet.drawString(margin + 24 * mm, legend_y, "Portal: Tor mit Buchstabe. Gleiche Buchstaben gehören zusammen.")
    step_symbol(page_width - margin - 5 * mm, legend_y - 4 * mm)
    sheet.setFont("Helvetica", 11)
    sheet.drawRightString(page_width - margin - 12 * mm, legend_y - 6 * mm, "Treppe:")
    sheet.drawString(margin, legend_y - 6 * mm, "Ein Stern * am Portal heißt: Auch Gegner dürfen durch.")

    # list of connections: the palace as a graph
    table_top = legend_y - 13 * mm
    column_width = (page_width - 2 * margin) / 2
    entries = {"ground": ("1 – 2  Tür", "2 – 3  Tür", "2 – 4  Tür", "1 – 5  Portal A", "3 – 5  Portal B*"),
               "upper": ("5 – 1  Portal A", "5 – 3  Portal B*", "6 – 4  Tür", "6 – 7  Tür"),
               "tower": ("8 – 7  Tür",)}.get(floor, ())
    sheet.setFont("Helvetica-Bold", 11)
    sheet.drawString(margin, table_top, "Verbindungen (von Raum – nach Raum, Tür, Portal oder Treppe)")
    for index in range(8):
        x = margin + (index // 4) * column_width
        y = table_top - (index % 4 + 1) * 6.5 * mm
        sheet.setLineWidth(0.4)
        sheet.line(x, y - 1 * mm, x + column_width - 6 * mm, y - 1 * mm)
        if index < len(entries):
            sheet.setFont("Helvetica-Oblique", 11)
            sheet.drawString(x + 2 * mm, y, entries[index])
    if download_file:
        download_code.draw(sheet, download_file, page_width - margin, page_height - 8 * mm)
        download_code.notice(sheet)
    sheet.showPage()


if __name__ == "__main__":
    floor_page("ground")
    floor_page("upper")
    floor_page("tower")
    floor_page(None)
    sheet.save()
