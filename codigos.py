"""QR y Code128: ambos codifican INV-<id>, así apuntan al mismo producto."""
import io
import zxingcpp
from PIL import Image
from reportlab.graphics import renderPDF
from reportlab.graphics.barcode import createBarcodeDrawing
from reportlab.pdfgen import canvas

CAMPOS = ("SKU", "N° Único", "N° Artículo", "N° Serie", "N° CAS")

def etiqueta_pdf(art_id, nombre):
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(260, 260))
    c.drawCentredString(130, 240, nombre[:40])
    renderPDF.draw(createBarcodeDrawing("QR", value=f"INV-{art_id}", width=150, height=150), c, 55, 80)
    renderPDF.draw(createBarcodeDrawing("Code128", value=f"INV-{art_id}", width=220, height=60,
                                        humanReadable=True), c, 20, 10)
    c.save()
    return buf.getvalue()

def leer(archivo):
    r = zxingcpp.read_barcodes(Image.open(archivo))
    return r[0].text.strip() if r else None

def buscar(arts, codigo):
    hallados = [a for a in arts if codigo == f"INV-{a['id']}"
                or any(str(a.get(c, "")).strip() == codigo for c in CAMPOS)]
    return hallados[0] if len(hallados) == 1 else None
