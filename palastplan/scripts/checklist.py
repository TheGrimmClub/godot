"""Create the checklist worksheet AB01: what you need before you start."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import simpleSplit
from reportlab.pdfgen import canvas

import download_code

FILE_NAME = "AB01__Checkliste.pdf"
SECTIONS = (
    ("Hardware", (
        "PC mit Netzteil oder Ladegerät",
        "Tastatur und Maus",
        "Bildschirm mit ausreichend Platz. Die Godot-Umgebung braucht viel Platz.",
        "USB-Stick zum Sichern und Verteilen von Dateien",
        "vielleicht: ein Mobilgerät mit Kamera, um schnell Notizen oder Informationen zu digitalisieren "
        "oder um Audiobeiträge zu hören",
    )),
    ("Software", (
        "Betriebssystem (und Version): ______________________________",
        "Applikation: Godot mit Plugin „101 GD Tour (German)“",
        "Applikation: Terminal",
        "Applikation: Datei-Browser",
        "Applikation: Internet-Browser",
        "Applikation: Bildanzeige",
    )),
    ("Denkmaterial", (
        "Dieses Arbeitsbuch",
        "Quietscheente oder Kuscheltier",
        "ein Stift, mit dem Du gut schreiben kannst",
        "ein Heft oder Collage-Block",
        "vielleicht: eine Korkwand oder ein Whiteboard, wenn Du dort Ideen sammeln willst",
    )),
)

page_width, page_height = A4
margin = 16 * mm
box = 5 * mm
text_left = margin + box + 4 * mm

sheet = canvas.Canvas(FILE_NAME, pagesize=A4)
sheet.setTitle("AB01 – Meine Checkliste")
top = page_height - margin
sheet.setFont("Helvetica-Bold", 18)
sheet.drawString(margin, top - 6 * mm, "AB01 – Meine Checkliste")
sheet.setFont("Helvetica", 11)
sheet.drawString(margin, top - 16 * mm, "Hake ab, was Du schon hast.")
sheet.drawString(margin, top - 27 * mm, "Name: ______________________________")
download_code.draw(sheet, FILE_NAME, page_width - margin, top)

y = top - 44 * mm
for heading, entries in SECTIONS:
    sheet.setFont("Helvetica-Bold", 14)
    sheet.drawString(margin, y, heading)
    y -= 10 * mm
    for entry in entries:
        sheet.rect(margin, y - 1 * mm, box, box)
        sheet.setFont("Helvetica", 12)
        for line in simpleSplit(entry, "Helvetica", 12, page_width - margin - text_left):
            sheet.drawString(text_left, y, line)
            y -= 6 * mm
        y -= 4 * mm
    y -= 5 * mm

download_code.notice(sheet)
sheet.showPage()
sheet.save()
