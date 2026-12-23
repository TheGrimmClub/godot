"""One overview page: all three floors of the example and the palace as a graph."""
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

import download_code

import palace_floor_plan as plan

sheet = canvas.Canvas("AB08__Beispielpalast_Übersicht.pdf", pagesize=plan.A4)
sheet.setTitle("AB08 – Mein Palast: Gesamtplan")
plan.sheet = sheet
plan.identifier = "AB08"
plan.download_file = None  # one code for the whole page, not one per floor
finish_page = sheet.showPage
sheet.showPage = lambda: None  # keep all floors on one page

half_width, half_height = plan.page_width / 2, plan.page_height / 2
for floor, x, y in (("ground", 0, half_height), ("upper", half_width, half_height), ("tower", 0, 0)):
    sheet.saveState()
    sheet.translate(x, y)
    sheet.scale(0.5, 0.5)
    plan.floor_page(floor)
    sheet.restoreState()

# fourth quarter: a simple graph; left, middle and right are as on the floor plans
def position(x, y):
    return half_width + x * mm, y * mm


left, middle, right = 22, 52, 82
rooms = {1: (left, 116), 2: (middle, 116), 3: (right, 116),  # first row
         5: (right, 90),                                      # second row
         4: (middle, 84), 6: (middle, 62), 7: (middle, 40), 8: (middle, 19)}   # one below the other

sheet.setFont("Helvetica-Bold", 12)
sheet.drawString(half_width + 8 * mm, half_height - 14 * mm, "AB08 – Der ganze Palast als Graph")

sheet.setLineWidth(1.5)
for first, second in ((1, 2), (2, 3), (2, 4), (4, 6), (6, 7), (7, 8)):
    sheet.line(*position(*rooms[first]), *position(*rooms[second]))

# portals: a gate (ellipse standing on a straight line), referenced at both ends
def gate(x, y, name):
    sheet.setLineWidth(1.5)
    sheet.setFillGray(1)
    arch = sheet.beginPath()
    arch.arc(*position(x - 4.5, y - 15), *position(x + 4.5, y + 5), startAng=0, extent=180)
    arch.close()
    sheet.drawPath(arch, stroke=1, fill=1)
    sheet.line(*position(x - 6, y - 5), *position(x + 6, y - 5))
    sheet.setFillGray(0)
    sheet.setFont("Helvetica-Bold", 10)
    sheet.drawCentredString(*position(x, y - 2.5), name)


def door_gate(x, y):
    sheet.setLineWidth(1.5)
    sheet.setFillGray(1)
    arch = sheet.beginPath()
    arch.arc(*position(x - 3, y - 10), *position(x + 3, y + 3.5), startAng=0, extent=180)
    arch.close()
    sheet.drawPath(arch, stroke=1, fill=1)
    sheet.line(*position(x - 4, y - 3.25), *position(x + 4, y - 3.25))
    sheet.setFillGray(0)


sheet.setDash(3, 2)
sheet.line(*position(left, 116), *position(left, 92))          # room 1 to portal A
sheet.line(*position(right - 16, 90), *position(right, 90))    # room 5 to portal A
sheet.line(*position(right, 116), *position(right, 102))       # room 3 to portal B*
sheet.line(*position(right, 90), *position(right, 70))         # room 5 to portal B*
sheet.setDash()
gate(left, 92, "A")
gate(right - 16, 90, "A")
gate(right, 102, "B*")
gate(right, 70, "B*")
# doors along the first row: a gate without a letter
door_gate((left + middle) / 2, 116)
door_gate((middle + right) / 2, 116)

# rooms: squares with their number
for room, (x, y) in rooms.items():
    if room in (4, 7):
        continue  # drawn as a staircase below
    sheet.setLineWidth(1.5)
    sheet.setFillGray(1)
    sheet.rect(*position(x - 5, y - 5), 10 * mm, 10 * mm, stroke=1, fill=1)
    sheet.setFillGray(0)
    sheet.setFont("Helvetica-Bold", 13)
    sheet.drawCentredString(*position(x, y - 1.7), str(room))
# staircases are rooms of their own, drawn as steps with their number inside
def staircase_room(x, y, number):
    sheet.setLineWidth(1.5)
    path = sheet.beginPath()
    path.moveTo(*position(x - 7, y - 6))
    for step in range(3):
        path.lineTo(*position(x - 7 + step * 14 / 3, y - 6 + (step + 1) * 4))
        path.lineTo(*position(x - 7 + (step + 1) * 14 / 3, y - 6 + (step + 1) * 4))
    path.lineTo(*position(x + 7, y - 6))
    path.close()
    sheet.setFillGray(1)
    sheet.drawPath(path, stroke=1, fill=1)
    sheet.setFillGray(0)
    sheet.setFont("Helvetica-Bold", 13)
    sheet.drawCentredString(*position(x + 1.5, y - 4), str(number))


staircase_room(*rooms[4], 4)
staircase_room(*rooms[7], 7)
for height in (100, 72.5, 51.5, 29):  # doors 2-4, 4-6, 6-7 and 7-8
    door_gate(middle, height)

sheet.setFont("Helvetica", 9)
sheet.drawString(half_width + 8 * mm, 9 * mm, "Quadrat: Raum · Tor: Tür · Stufen: Treppe")
sheet.drawString(half_width + 8 * mm, 5 * mm, "Tor mit Buchstabe: Portal. Gleiche gehören zusammen.")
download_code.draw(sheet, "AB08__Beispielpalast_Übersicht.pdf", half_width + 40 * mm, 56 * mm, 30 * mm)
download_code.notice(sheet)
finish_page()
sheet.save()
