from reportlab.pdfgen import canvas
import uuid, os

def create_pdf(text):
    os.makedirs("static/pdf", exist_ok=True)
    filename = f"{uuid.uuid4()}.pdf"
    path = f"static/pdf/{filename}"

    c = canvas.Canvas(path)
    y = 800
    for line in text.split("\n"):
        c.drawString(50, y, line)
        y -= 20
    c.save()

    return f"/{path}"