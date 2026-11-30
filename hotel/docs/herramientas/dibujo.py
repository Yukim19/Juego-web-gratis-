"""Mini motor de dibujo (PIL) para diagramas UML y diagramas de flujo."""
import math
from PIL import Image, ImageDraw, ImageFont

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANSI = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"
SANSBI = "/usr/share/fonts/truetype/liberation/LiberationSans-BoldItalic.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_I = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Oblique.ttf"
S = 2  # escala

NEGRO = (35, 38, 45); BLANCO = (255, 255, 255)
AZUL = (222, 236, 252); AZUL_B = (52, 101, 164)
VERDE = (222, 245, 228); VERDE_B = (46, 125, 70)
AMAR = (255, 244, 205); AMAR_B = (176, 130, 20)
ROJO = (253, 228, 228); ROJO_B = (176, 56, 56)
GRIS = (240, 241, 244); GRIS_B = (120, 126, 138)
MORADO = (238, 229, 250); MORADO_B = (110, 70, 170)


class Lienzo:
    def __init__(self, w, h, fondo=BLANCO):
        self.w, self.h = w, h
        self.img = Image.new("RGB", (w * S, h * S), fondo)
        self.d = ImageDraw.Draw(self.img)
        self._f = {}

    def fuente(self, ruta, tam):
        k = (ruta, tam)
        if k not in self._f:
            self._f[k] = ImageFont.truetype(ruta, int(tam * S))
        return self._f[k]

    def ancho(self, txt, ruta=SANS, tam=13):
        return self.fuente(ruta, tam).getlength(txt) / S

    # ---------------------------------------------------------------- texto
    def texto(self, x, y, txt, ruta=SANS, tam=13, color=NEGRO, ancla="la"):
        self.d.text((x * S, y * S), txt, font=self.fuente(ruta, tam), fill=color, anchor=ancla)

    def texto_centrado(self, cx, cy, txt, ruta=SANS, tam=13, color=NEGRO, interlineado=1.35):
        lineas = txt.split("\n")
        alto = len(lineas) * tam * interlineado
        y = cy - alto / 2 + tam * interlineado / 2
        for l in lineas:
            self.texto(cx, y, l, ruta, tam, color, "mm")
            y += tam * interlineado

    # --------------------------------------------------------------- formas
    def rect(self, x, y, w, h, fill=BLANCO, borde=NEGRO, grosor=1.5, radio=0):
        b = [x * S, y * S, (x + w) * S, (y + h) * S]
        if radio:
            self.d.rounded_rectangle(b, radius=radio * S, fill=fill, outline=borde, width=int(grosor * S))
        else:
            self.d.rectangle(b, fill=fill, outline=borde, width=int(grosor * S))

    def elipse(self, cx, cy, rx, ry, fill=BLANCO, borde=NEGRO, grosor=1.5):
        self.d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                       fill=fill, outline=borde, width=int(grosor * S))

    def poligono(self, pts, fill=BLANCO, borde=NEGRO, grosor=1.5):
        P = [(x * S, y * S) for x, y in pts]
        self.d.polygon(P, fill=fill)
        self.d.line(P + [P[0]], fill=borde, width=int(grosor * S), joint="curve")

    # --------------------------------------------------------------- líneas
    def linea(self, pts, color=NEGRO, grosor=1.5, punteada=False):
        P = [(x * S, y * S) for x, y in pts]
        if not punteada:
            self.d.line(P, fill=color, width=int(grosor * S), joint="curve")
            return
        for (x1, y1), (x2, y2) in zip(P, P[1:]):
            L = math.hypot(x2 - x1, y2 - y1)
            if L == 0:
                continue
            ux, uy = (x2 - x1) / L, (y2 - y1) / L
            t = 0
            while t < L:
                t2 = min(t + 8 * S, L)
                self.d.line([(x1 + ux * t, y1 + uy * t), (x1 + ux * t2, y1 + uy * t2)], fill=color, width=int(grosor * S))
                t += 14 * S

    def punta(self, pts, tipo="abierta", color=NEGRO, tam=11):
        """Dibuja la punta al final de la polilínea. tipo: abierta | llena | triangulo | rombo | rombo_vacio"""
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        ang = math.atan2(y2 - y1, x2 - x1)
        ux, uy = math.cos(ang), math.sin(ang)
        px, py = -uy, ux

        def P(a, b):  # a hacia atrás, b lateral
            return ((x2 - ux * a + px * b), (y2 - uy * a + py * b))
        if tipo in ("abierta",):
            self.linea([P(tam, tam * .5), (x2, y2), P(tam, -tam * .5)], color, 1.5)
        elif tipo == "llena":
            self.poligono([(x2, y2), P(tam, tam * .45), P(tam, -tam * .45)], fill=color, borde=color, grosor=1)
        elif tipo == "triangulo":
            self.poligono([(x2, y2), P(tam + 2, (tam + 2) * .5), P(tam + 2, -(tam + 2) * .5)], fill=BLANCO, borde=color, grosor=1.5)
        elif tipo in ("rombo", "rombo_vacio"):
            self.poligono([(x2, y2), P(tam, tam * .4), P(tam * 2, 0), P(tam, -tam * .4)],
                          fill=color if tipo == "rombo" else BLANCO, borde=color, grosor=1.5)

    def flecha(self, pts, tipo="llena", color=NEGRO, punteada=False, grosor=1.5):
        # acorta para que la línea no tape la punta hueca
        self.linea(pts, color, grosor, punteada)
        self.punta(pts, tipo, color)

    def guardar(self, ruta):
        self.img.save(ruta, optimize=True)


# ------------------------------------------------------------ cajas UML
def caja_clase(L, x, y, w, nombre, atributos=(), metodos=(), estereotipo=None,
               abstracta=False, fill=AZUL, borde=AZUL_B, tam=12.5):
    """Dibuja una clase UML y devuelve (x, y, w, h)."""
    alto_l = 17
    cab = 22 + (15 if estereotipo else 0)
    h_attr = max(len(atributos), 1) * alto_l + 8 if atributos else 10
    h_met = max(len(metodos), 1) * alto_l + 8 if metodos else 10
    h = cab + h_attr + h_met
    L.rect(x, y, w, h, fill=fill, borde=borde, grosor=1.8)
    yy = y + 4
    if estereotipo:
        L.texto(x + w / 2, yy + 7, f"«{estereotipo}»", SANS, 11, NEGRO, "mm")
        yy += 15
    fuente = SANSBI if abstracta else SANSB
    L.texto(x + w / 2, yy + 9, nombre, fuente, 14, NEGRO, "mm")
    y1 = y + cab
    L.linea([(x, y1), (x + w, y1)], borde, 1.5)
    yy = y1 + 5
    for a in atributos:
        L.texto(x + 8, yy, a, MONO, tam, NEGRO)
        yy += alto_l
    y2 = y1 + h_attr
    L.linea([(x, y2), (x + w, y2)], borde, 1.5)
    yy = y2 + 5
    for m in metodos:
        # los métodos abstractos (prefijo "*") se escriben en cursiva
        if m.startswith("*"):
            L.texto(x + 8, yy, m[1:], MONO_I, tam, NEGRO)
        else:
            L.texto(x + 8, yy, m, MONO, tam, NEGRO)
        yy += alto_l
    return (x, y, w, h)
