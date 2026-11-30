#!/usr/bin/env python3
"""Genera el informe del proyecto (Word) con python-docx. Uso: python3 docs/herramientas/informe.py"""
import os, re, glob, tempfile
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor, Cm
from PIL import Image

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CAPT = os.path.join(RAIZ, "docs", "capturas")
DIAG = os.path.join(RAIZ, "docs", "diagramas")
SAL = os.path.join(RAIZ, "docs", "salidas")
TMP = tempfile.mkdtemp()
SALIDA = os.path.join(RAIZ, "docs", "Proyecto_Final_COMP2400_Sistema_Hotel.docx")

AZUL = RGBColor(0x1F, 0x3A, 0x6E)
GRIS = RGBColor(0x55, 0x5B, 0x66)
FECHA_ENTREGA = "2 de diciembre de 2026"

doc = Document()
n_fig = [0]
n_tab = [0]


# ------------------------------------------------------------------ utilidades
def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def linea(archivo, patron):
    """Número de la primera línea de src/<archivo> que contiene el patrón."""
    for i, l in enumerate(leer(os.path.join(RAIZ, archivo)).split("\n"), 1):
        if patron in l:
            return i
    raise ValueError(f"{patron} no está en {archivo}")


def loc(archivo):
    return len(leer(os.path.join(RAIZ, archivo)).rstrip("\n").split("\n"))


def estilo_base():
    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.line_spacing = 1.12
    for nombre, tam, color in (("Heading 1", 18, AZUL), ("Heading 2", 14, AZUL), ("Heading 3", 12, RGBColor(0x2D, 0x4F, 0x8E))):
        h = doc.styles[nombre]
        h.font.name = "Calibri"
        h.font.size = Pt(tam)
        h.font.bold = True
        h.font.color.rgb = color
        h.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
        h.paragraph_format.space_before = Pt(16 if nombre == "Heading 1" else 12)
        h.paragraph_format.space_after = Pt(6)
        h.paragraph_format.keep_with_next = True
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    sec.left_margin = sec.right_margin = Inches(1)
    sec.top_margin = sec.bottom_margin = Inches(0.9)


def campo(par, instr):
    r = par.add_run()
    for tipo, txt in (("begin", None), (None, instr), ("end", None)):
        if tipo:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), tipo)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
        r._r.append(e)
    return r


def encabezado_pie():
    sec = doc.sections[0]
    sec.different_first_page_header_footer = True
    hp = sec.header.paragraphs[0]
    hp.text = "COMP 2400 — Proyecto Final: Sistema de Gestión de Reservaciones para un Hotel"
    hp.runs[0].font.size = Pt(9); hp.runs[0].font.color.rgb = GRIS
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = fp.add_run("Página "); r.font.size = Pt(9); r.font.color.rgb = GRIS
    c = campo(fp, "PAGE"); c.font.size = Pt(9); c.font.color.rgb = GRIS


def H1(t, salto=True):
    if salto:
        doc.add_page_break()
    return doc.add_heading(t, 1)


def H2(t):
    return doc.add_heading(t, 2)


def H3(t):
    return doc.add_heading(t, 3)


def P(txt="", negrita=False, cursiva=False, centrado=False, tam=None, color=None, espacio=None):
    p = doc.add_paragraph()
    partes = re.split(r"(\*\*.+?\*\*)", txt)
    for parte in partes:
        if parte.startswith("**") and parte.endswith("**"):
            r = p.add_run(parte[2:-2]); r.bold = True
        else:
            r = p.add_run(parte); r.bold = negrita
        r.italic = cursiva
        if tam: r.font.size = Pt(tam)
        if color: r.font.color.rgb = color
    if centrado: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if espacio is not None: p.paragraph_format.space_after = Pt(espacio)
    return p


def B(items, estilo="List Bullet"):
    for it in items:
        p = doc.add_paragraph(style=estilo)
        for parte in re.split(r"(\*\*.+?\*\*)", it):
            if parte.startswith("**") and parte.endswith("**"):
                p.add_run(parte[2:-2]).bold = True
            else:
                p.add_run(parte)
        p.paragraph_format.space_after = Pt(2)


def N(items):
    B(items, "List Number")


def sombrear(celda, hex_color):
    tcPr = celda._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hex_color)
    tcPr.append(sh)


def T(encabezado, filas, anchos=None, titulo=None, tam=9.5):
    """Tabla con encabezado sombreado. anchos en pulgadas."""
    if titulo:
        n_tab[0] += 1
        p = P(f"Tabla {n_tab[0]}. {titulo}", negrita=True, tam=10, color=GRIS, espacio=3)
        p.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=len(encabezado))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(encabezado):
        c = t.rows[0].cells[i]
        c.text = ""
        r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(tam); r.font.color.rgb = RGBColor(255, 255, 255)
        sombrear(c, "1F3A6E")
    # repetir encabezado en cada página
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    for k, fila in enumerate(filas):
        cells = t.add_row().cells
        for i, val in enumerate(fila):
            cells[i].text = ""
            par = cells[i].paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            for parte in re.split(r"(\*\*.+?\*\*)", str(val)):
                if parte.startswith("**") and parte.endswith("**"):
                    rr = par.add_run(parte[2:-2]); rr.bold = True
                else:
                    rr = par.add_run(parte)
                rr.font.size = Pt(tam)
            if k % 2 == 1:
                sombrear(cells[i], "EEF2F9")
        # no partir filas entre páginas
        trPr = t.rows[-1]._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); trPr.append(cs)
    if anchos:
        t.autofit = False
        for i, gc in enumerate(t._tbl.tblGrid.gridCol_lst):
            gc.w = Inches(anchos[i])
        for row in t.rows:
            for i, w in enumerate(anchos):
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def CODE(texto, tam=8.5):
    """Bloque de texto monoespaciado con fondo gris."""
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.rows[0].cells[0]
    sombrear(c, "F3F4F6")
    c.text = ""
    lineas = texto.rstrip("\n").split("\n")
    for i, l in enumerate(lineas):
        par = c.paragraphs[0] if i == 0 else c.add_paragraph()
        par.paragraph_format.space_after = Pt(0)
        par.paragraph_format.line_spacing = 1.0
        r = par.add_run(l if l else " ")
        r.font.name = "Consolas"; r.font.size = Pt(tam)
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        r._element.rPr.rFonts.set(qn("w:cs"), "Consolas")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def IMG(ruta, leyenda, ancho=6.5, alto_max=8.2):
    """Inserta imagen (reducida a ≤1700 px) con leyenda numerada."""
    im = Image.open(ruta).convert("RGB")
    if im.width > 1500:
        im = im.resize((1500, int(im.height * 1500 / im.width)), Image.LANCZOS)
    tmp = os.path.join(TMP, os.path.basename(ruta))
    im.save(tmp, optimize=True)
    ratio = im.height / im.width
    w = min(ancho, alto_max / ratio)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(tmp, width=Inches(w))
    n_fig[0] += 1
    c = P(f"Figura {n_fig[0]}. {leyenda}", cursiva=True, centrado=True, tam=9.5, color=GRIS, espacio=10)
    return c


def CAP(nombre_base, leyenda_base, ancho=6.0):
    """Inserta todas las partes docs/capturas/<nombre>_pN.png"""
    partes = sorted(glob.glob(os.path.join(CAPT, nombre_base + "_p*.png")),
                    key=lambda r: int(re.search(r"_p(\d+)\.png", r).group(1)))
    for i, r in enumerate(partes, 1):
        suf = f" (parte {i} de {len(partes)})" if len(partes) > 1 else ""
        IMG(r, leyenda_base + suf, ancho=ancho, alto_max=7.6)


def nota(txt):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.rows[0].cells[0]
    sombrear(c, "FFF4CD")
    c.text = ""
    r = c.paragraphs[0].add_run(txt); r.font.size = Pt(10)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


# ------------------------------------------------------------- datos reales
def resultados_pruebas():
    """Cuenta pruebas por clase a partir de la salida real de JUnit."""
    texto = leer(os.path.join(SAL, "10_pruebas_junit.txt"))
    clases, actual = {}, None
    for l in texto.split("\n"):
        m = re.match(r"^│  ├─ (\w+Test) ✔", l) or re.match(r"^│  └─ (\w+Test) ✔", l)
        if m:
            actual = m.group(1); clases[actual] = []
            continue
        m = re.match(r"^│  [│ ]  [├└]─ (.+?) ✔\s*$", l)
        if m and actual:
            clases[actual].append(m.group(1))
    tot = re.search(r"\[\s*(\d+) tests successful", texto)
    fal = re.search(r"\[\s*(\d+) tests failed", texto)
    return clases, int(tot.group(1)), int(fal.group(1))


CLASES_T, TOTAL_OK, TOTAL_FAIL = resultados_pruebas()
assert TOTAL_FAIL == 0 and TOTAL_OK == sum(len(v) for v in CLASES_T.values()), (TOTAL_OK, CLASES_T.keys())

exec(open(os.path.join(os.path.dirname(__file__), "informe_contenido.py"), encoding="utf-8").read())

doc.save(SALIDA)
print("Guardado:", SALIDA, f"({n_fig[0]} figuras, {n_tab[0]} tablas)")
