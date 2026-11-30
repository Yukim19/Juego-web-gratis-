#!/usr/bin/env python3
"""Genera las capturas (PNG) de la consola y del código fuente para el informe.

 - Consola: renderiza los .txt de docs/salidas (salida REAL del programa).
 - Código:  renderiza fragmentos de src/ con resaltado de sintaxis (Pygments).
Uso:  python3 docs/herramientas/capturas.py
"""
import io, os, re
from PIL import Image, ImageDraw, ImageFont
from pygments import highlight
from pygments.lexers import JavaLexer
from pygments.formatters import ImageFormatter

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SALIDAS = os.path.join(RAIZ, "docs", "salidas")
CAPT = os.path.join(RAIZ, "docs", "capturas")
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
ESC = 2  # factor de escala (más nitidez)

BG = (30, 31, 34); FG = (212, 214, 218); BAR = (52, 54, 58)
VERDE = (106, 200, 120); ROJO = (240, 110, 110); CYAN = (100, 190, 230); AMAR = (230, 200, 110); GRIS = (130, 135, 145)


def ventana(contenido, titulo):
    """Envuelve una imagen con una barra de título estilo ventana."""
    w, h = contenido.size
    barra = 34 * ESC
    img = Image.new("RGB", (w, h + barra), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, barra], fill=BAR)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        cx = (18 + 20 * i) * ESC
        d.ellipse([cx - 6 * ESC, barra // 2 - 6 * ESC, cx + 6 * ESC, barra // 2 + 6 * ESC], fill=c)
    f = ImageFont.truetype(SANS, 13 * ESC)
    tw = d.textlength(titulo, font=f)
    d.text(((w - tw) / 2, barra // 2 - 8 * ESC), titulo, font=f, fill=(190, 192, 198))
    img.paste(contenido, (0, barra))
    return img


PROMPTS = ("Seleccione una opción", "Opción:", "Nombre completo", "Teléfono:", "Correo electrónico", "Número de",
           "Nuevo nombre", "Nuevo teléfono", "Nuevo correo", "Texto a buscar", "¿Eliminar", "Tipo (", "Precio por noche",
           "Fecha de", "Números separados", "¿Guardar", "Habitaciones disponibles")


def es_prompt(s):
    return s.startswith(PROMPTS) and not s.startswith("Habitaciones disponibles")


def color_linea(l):
    s = l.strip()
    if s.startswith("$"):
        return AMAR
    if s.startswith("✔") or s.endswith("✔") or "successful" in s and "[" in s:
        return VERDE
    if s.startswith("✘"):
        return ROJO
    if re.match(r"^(=+|-+)$", s) or s.startswith("---") and s.endswith("---"):
        return CYAN
    if s.isupper() and len(s) > 6 or s.startswith("REPORTE") or s.startswith("OCUPACI"):
        return CYAN
    if es_prompt(s):
        return None  # se resuelve con prompt
    return FG


def render_terminal(lineas, titulo, destino):
    fs = 15 * ESC
    f = ImageFont.truetype(MONO, fs)
    fb = ImageFont.truetype(MONOB, fs)
    ancho_car = f.getlength("M")
    cols = max([len(l) for l in lineas] + [60])
    cols = min(cols, 110)
    pad = 16 * ESC
    alto_l = int(fs * 1.32)
    W = int(cols * ancho_car + pad * 2)
    H = alto_l * len(lineas) + pad * 2
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    y = pad
    for l in lineas:
        s = l.rstrip("\n")
        # prompt de entrada: "Texto: valor"  -> el valor (lo escrito por el usuario) en amarillo
        m = re.match(r"^(.*?(?:: ))(\S.*)?$", s)
        col = color_linea(s)
        if col is None and m and m.group(2) is not None and es_prompt(s):
            pref, val = m.group(1), m.group(2)
            d.text((pad, y), pref, font=f, fill=FG)
            d.text((pad + f.getlength(pref), y), val, font=fb, fill=AMAR)
        else:
            d.text((pad, y), s, font=fb if col in (CYAN,) else f, fill=col or FG)
        y += alto_l
    ventana(img, titulo).save(destino, optimize=True)


def partir(lineas, maximo=44):
    """Parte una lista de líneas en bloques ≤ maximo, cortando en líneas en blanco."""
    partes, i = [], 0
    while i < len(lineas):
        fin = min(i + maximo, len(lineas))
        if fin < len(lineas):
            j = fin
            while j > i + maximo // 2 and lineas[j - 1].strip() != "":
                j -= 1
            fin = j if j > i + maximo // 2 else fin
        partes.append(lineas[i:fin])
        i = fin
    return partes


def colapsar_menus(lineas):
    """Los menús que ya se mostraron (idénticos) se reemplazan por una línea marcada con ⋮.
    La captura lo indica explícitamente; el .txt original conserva la salida completa."""
    res, vistos, i = [], set(), 0
    while i < len(lineas):
        l = lineas[i]
        es_cab = l.startswith("=====") or (l.startswith("--- ") and l.rstrip().endswith("---"))
        if es_cab:
            j = i
            while j < len(lineas) and not re.match(r"^(Seleccione una opción|Opción): ", lineas[j]):
                j += 1
                if j - i > 16:
                    break
            if j < len(lineas) and re.match(r"^(Seleccione una opción|Opción): ", lineas[j]) and j - i <= 16:
                bloque = tuple(lineas[i:j])
                if bloque in vistos:
                    res.append("  [···] se vuelve a mostrar el mismo menú")
                else:
                    vistos.add(bloque)
                    res.extend(bloque)
                i = j
                continue
        res.append(l)
        i += 1
    return res


def terminal_desde_txt(nombre, titulo, maximo=44):
    with open(os.path.join(SALIDAS, nombre + ".txt"), encoding="utf-8") as fh:
        lineas = fh.read().rstrip("\n").split("\n")
    if nombre[:2] in ("02", "03", "04", "05", "06", "07"):
        lineas = colapsar_menus(lineas)
    partes = partir(lineas, maximo)
    archivos = []
    for n, p in enumerate(partes, 1):
        # quitar blancos iniciales/finales
        while p and not p[0].strip():
            p = p[1:]
        while p and not p[-1].strip():
            p = p[:-1]
        t = titulo + (f"  (parte {n}/{len(partes)})" if len(partes) > 1 else "")
        dest = os.path.join(CAPT, f"{nombre}_p{n}.png")
        render_terminal(p, t, dest)
        archivos.append(dest)
    return archivos


def extraer(ruta, inicio, n):
    """Devuelve (texto, numero_de_primera_linea): n líneas desde la que contiene 'inicio'."""
    with open(os.path.join(RAIZ, ruta), encoding="utf-8") as fh:
        L = fh.read().split("\n")
    a = next(i for i, l in enumerate(L) if inicio in l)
    # incluye el comentario Javadoc que precede a la línea, si existe
    while a > 0 and (L[a - 1].strip().startswith(("*", "/**", "@")) ):
        a -= 1
    return "\n".join(L[a:a + n]), a + 1


def render_codigo(ruta, inicio, n, nombre, titulo=None):
    texto, n0 = extraer(ruta, inicio, n)
    fmt = ImageFormatter(font_name="DejaVu Sans Mono", font_size=15 * ESC, style="monokai",
                         line_numbers=True, line_number_start=n0, line_pad=3 * ESC,
                         image_pad=14 * ESC, line_number_bg="#25262a", line_number_fg="#6f7480",
                         line_number_separator=False, line_number_pad=10 * ESC)
    png = highlight(texto, JavaLexer(), fmt)
    img = Image.open(io.BytesIO(png)).convert("RGB")
    dest = os.path.join(CAPT, nombre + ".png")
    ventana(img, titulo or ruta).save(dest, optimize=True)
    return dest


CODIGOS = [
    # (archivo, línea de inicio, nº de líneas, nombre de la captura)
    ("src/modelo/Facturable.java", "package modelo", 15, "codigo_facturable"),
    ("src/modelo/Habitacion.java", "public abstract class Habitacion", 28, "codigo_habitacion_a"),
    ("src/modelo/Habitacion.java", "métodos abstractos", 26, "codigo_habitacion_b"),
    ("src/modelo/Habitacion.java", "Facturable + sobrecarga", 28, "codigo_habitacion_c"),
    ("src/modelo/Suite.java", "Suite: sala, cocina", 44, "codigo_suite"),
    ("src/modelo/HabitacionDeluxe.java", "Habitación Deluxe: dos camas", 46, "codigo_deluxe"),
    ("src/modelo/Cliente.java", "Representa a un cliente", 40, "codigo_cliente_constructores"),
    ("src/modelo/Cliente.java", "public void setNombre", 22, "codigo_cliente_validacion"),
    ("src/modelo/Reservacion.java", "Reservación de una habitación", 36, "codigo_reservacion_composicion"),
    ("src/modelo/Reservacion.java", "Suma noche por noche", 36, "codigo_reservacion_costos"),
    ("src/excepciones/HabitacionNoDisponibleException.java", "package excepciones", 14, "codigo_excepcion"),
    ("src/excepciones/DatosInvalidosException.java", "package excepciones", 14, "codigo_excepcion2"),
    ("src/persistencia/ArchivoManager.java", "public void guardarClientes", 12, "codigo_archivo_guardar"),
    ("src/persistencia/ArchivoManager.java", "public Cliente[] cargarClientes", 30, "codigo_archivo_cargar"),
    ("src/servicio/Hotel.java", "Clase de servicio que concentra", 48, "codigo_hotel_arreglos"),
    ("src/servicio/Hotel.java", "Crea una reservación con servicios", 38, "codigo_hotel_reservar"),
    ("src/servicio/Hotel.java", "Check-in: la habitación pasa", 24, "codigo_hotel_checkin"),
    ("src/servicio/Hotel.java", "Check-out: la habitación vuelve", 32, "codigo_hotel_checkout"),
    ("src/principal/Main.java", "Punto de entrada", 42, "codigo_main"),
    ("src/principal/Menu.java", "Ciclo principal del programa", 42, "codigo_menu"),
    ("test/modelo/HabitacionTest.java", "Polimorfismo: la misma variable", 10, "codigo_test_polimorfismo"),
    ("test/servicio/HotelTest.java", "Flujo completo: reservar", 22, "codigo_test_integracion"),
    ("test/principal/SistemaTest.java", "Escenario completo de un huésped", 28, "codigo_test_sistema"),
]

TERMINALES = [
    ("01_menu_principal", "Consola — Menú principal", 44),
    ("02_clientes", "Consola — Gestión de clientes", 46),
    ("03_habitaciones", "Consola — Gestión de habitaciones", 46),
    ("04_reservaciones", "Consola — Reservaciones", 46),
    ("05_checkin_checkout", "Consola — Check-in y check-out", 46),
    ("06_reportes", "Consola — Reportes", 46),
    ("07_errores", "Consola — Entradas inválidas", 44),
    ("08_archivos_txt", "Consola — Archivos de persistencia", 50),
    ("09_compilacion", "Consola — Compilación", 50),
    ("10_pruebas_junit", "Consola — Pruebas JUnit", 50),
]

if __name__ == "__main__":
    os.makedirs(CAPT, exist_ok=True)
    for nombre, titulo, mx in TERMINALES:
        for a in terminal_desde_txt(nombre, titulo, mx):
            print("OK", os.path.basename(a))
    for ruta, ini, n, nombre in CODIGOS:
        print("OK", os.path.basename(render_codigo(ruta, ini, n, nombre)))
