#!/usr/bin/env python3
"""Genera los diagramas UML y de flujo (PNG) en docs/diagramas."""
import os
from dibujo import *

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DEST = os.path.join(RAIZ, "docs", "diagramas")
os.makedirs(DEST, exist_ok=True)


def titulo(L, txt):
    L.texto(L.w / 2, 18, txt, SANSB, 17, NEGRO, "mm")


# =================================================================== 1. Clases (modelo)
def uml_modelo():
    L = Lienzo(1960, 1340)
    titulo(L, "Diagrama de clases UML — paquete modelo")
    fac = caja_clase(L, 760, 50, 380, "Facturable", [], ["*+calcularCosto(): double"], "interface", fill=MORADO, borde=MORADO_B)

    hab = caja_clase(L, 100, 230, 600, "Habitacion", [
        "-numero: int", "-precio: double", "-estado: EstadoHabitacion"], [
        "*+mostrarDetalles(): void", "*+getTipo(): String", "*+getCaracteristicas(): String[]",
        "*+getCapacidad(): int", "+getDescuentoEstadia(noches: int): double",
        "+calcularCosto(): double", "+calcularCostoEstadia(noches: int): double",
        "+calcularCostoEstadia(noches: int, desc: double): double",
        "+getNumero()/setNumero(int)  +getPrecio()/setPrecio(double)",
        "+getEstado()/setEstado(EstadoHabitacion)  +estaDisponible()"], abstracta=True, fill=AZUL)
    hx, hy, hw, hh = hab

    def sub(x, nombre, extra_m, desc):
        return caja_clase(L, x, 690, 300, nombre, [], [
            "+getTipo(): String", "+getCaracteristicas(): String[]", "+getCapacidad(): int"] + extra_m + [
            "+mostrarDetalles(): void"], fill=VERDE, borde=VERDE_B)
    s1 = sub(40, "HabitacionEstandar", [], "")
    s2 = sub(370, "HabitacionDeluxe", ["+getDescuentoEstadia(int): double"], "")
    s3 = sub(700, "Suite", ["+getDescuentoEstadia(int): double"], "")
    # constructores sobrecargados
    for (x, y, w, h), nom in ((s1, "HabitacionEstandar"), (s2, "HabitacionDeluxe"), (s3, "Suite")):
        L.texto(x + w / 2, y + h + 12, f"+{nom[:14]}(numero)  +{nom[:14]}(numero, precio)" if False else "constructores: (numero) y (numero, precio)", SANSI, 10.5, GRIS_B, "mm")

    res = caja_clase(L, 860, 230, 620, "Reservacion", [
        "-numero: int", "-cliente: Cliente", "-habitacion: Habitacion", "-fechaEntrada: LocalDate",
        "-fechaSalida: LocalDate", "-estado: EstadoReservacion", "-servicios: List<ServicioExtra>",
        "-costoFinal: double", "+IMPUESTO: double = 0.115"], [
        "+getNoches(): int", "+seSolapaCon(entrada, salida): boolean", "+estaVigente(): boolean",
        "+agregarServicio(s: ServicioExtra): void", "+calcularSubtotalHabitacion(): double",
        "+calcularDescuento(): double", "+calcularServicios(): double",
        "+calcularImpuesto(): double", "+calcularCosto(): double", "+generarFactura(): String",
        "+getters/setters con validación"], fill=AZUL)
    rx, ry, rw, rh = res

    cli = caja_clase(L, 1580, 230, 360, "Cliente", [
        "-id: int", "-nombre: String", "-telefono: String", "-email: String", "-hospedado: boolean"], [
        "+Cliente()", "+Cliente(id, nombre)", "+Cliente(id, nombre, tel, email)",
        "+getters/setters con validación", "+toString(): String"], fill=AMAR, borde=AMAR_B)

    e1 = caja_clase(L, 60, 1020, 240, "EstadoHabitacion", ["DISPONIBLE", "OCUPADA"], [], "enumeration", fill=GRIS, borde=GRIS_B)
    e2 = caja_clase(L, 880, 1020, 280, "EstadoReservacion", ["CONFIRMADA", "ACTIVA", "FINALIZADA", "CANCELADA"], [], "enumeration", fill=GRIS, borde=GRIS_B)
    e3 = caja_clase(L, 1190, 1020, 330, "ServicioExtra", ["DESAYUNO  ($15)", "SPA  ($60)", "LAVANDERIA  ($10)", "TRANSPORTE  ($25)"], [], "enumeration", fill=GRIS, borde=GRIS_B)
    e4 = caja_clase(L, 1550, 1020, 260, "Temporada", ["ALTA (x1.20)", "BAJA (x1.00)"], ["+de(fecha): Temporada"], "enumeration", fill=GRIS, borde=GRIS_B)

    # realización de interfaz (punteada, triángulo hueco)
    L.flecha([(400, hy), (400, 175), (860, 175), (860, 50 + 76)], "triangulo", MORADO_B, True)
    L.flecha([(1170, ry), (1170, 175), (1010, 175), (1010, 50 + 76)], "triangulo", MORADO_B, True)
    L.texto(630, 163, "«realiza»", SANSI, 11, MORADO_B, "mm")
    # herencia
    bus = 650
    L.linea([(190, 690), (190, bus), (850, bus)], VERDE_B)
    L.linea([(520, 690), (520, bus)], VERDE_B)
    L.linea([(850, 690), (850, bus)], VERDE_B)
    L.flecha([(400, bus), (400, hy + hh)], "triangulo", VERDE_B)
    L.linea([(190, bus), (400, bus)], VERDE_B)
    L.texto(430, 668, "herencia", SANSI, 11, VERDE_B, "la")
    # composición Reservacion ◆── Habitacion y Cliente
    L.flecha([(rx, 330), (hx + hw, 330)], "abierta", NEGRO)
    L.punta([(hx + hw, 330), (rx, 330)], "rombo", NEGRO)
    L.texto((hx + hw + rx) / 2, 312, "1  habitacion", SANS, 11, NEGRO, "mm")
    L.linea([(rx + rw, 330), (1580, 330)])
    L.punta([(1580, 330), (rx + rw, 330)], "rombo", NEGRO)
    L.texto((rx + rw + 1580) / 2, 312, "1  cliente", SANS, 11, NEGRO, "mm")
    # dependencias a enums
    L.flecha([(1080, ry + rh), (1080, 1010)], "abierta", GRIS_B, True)  # a EstadoReservacion
    L.flecha([(1300, ry + rh), (1300, 1010)], "abierta", GRIS_B, True)  # a ServicioExtra
    L.linea([(1470, ry + rh)])  # no-op
    L.flecha([(1430, ry + rh), (1430, 960), (1680, 960), (1680, 1010)], "abierta", GRIS_B, True)  # a Temporada
    L.texto(1750, 975, "«usa»", SANSI, 11, GRIS_B, "mm")
    L.flecha([(hx, 480), (30, 480), (30, 1060), (60, 1060)], "abierta", GRIS_B, True)
    L.texto(38, 700, "estado", SANSI, 11, GRIS_B, "la")
    # leyenda
    L.rect(60, 1215, 760, 105, fill=BLANCO, borde=GRIS_B, grosor=1)
    L.texto(75, 1226, "Leyenda", SANSB, 12, NEGRO)
    L.texto(75, 1248, "Triángulo hueco punteado: implementa interfaz     Triángulo hueco: herencia", SANS, 11, NEGRO)
    L.texto(75, 1268, "Rombo negro: composición (la reservación contiene objetos)", SANS, 11, NEGRO)
    L.texto(75, 1288, "Flecha punteada: dependencia / uso      Cursiva: método abstracto", SANS, 11, NEGRO)
    L.guardar(os.path.join(DEST, "uml_clases_modelo.png"))


# ============================================== 2. Clases de servicio / persistencia / excepciones
def uml_arquitectura():
    L = Lienzo(1960, 1160)
    titulo(L, "Diagrama UML — arquitectura por paquetes y dependencias")

    def paquete(x, y, w, h, nombre, color, borde):
        L.rect(x, y + 20, w, h - 20, fill=color, borde=borde, grosor=1.8)
        L.rect(x, y, 190, 26, fill=color, borde=borde, grosor=1.8)
        L.texto(x + 95, y + 13, nombre, SANSB, 13, NEGRO, "mm")

    paquete(40, 50, 560, 260, "paquete principal", AMAR, AMAR_B)
    main = caja_clase(L, 70, 100, 230, "Main", [], ["+main(args: String[]): void"], fill=BLANCO, borde=AMAR_B)
    menu = caja_clase(L, 330, 90, 250, "Menu", ["-hotel: Hotel", "-in: Scanner", "-eco: boolean"], [
        "+iniciar(): void", "-menuClientes()", "-menuHabitaciones()", "-menuReservaciones()", "-hacerCheckIn()", "-hacerCheckOut()", "-menuReportes()"], fill=BLANCO, borde=AMAR_B)

    paquete(700, 50, 640, 400, "paquete servicio", AZUL, AZUL_B)
    hotel = caja_clase(L, 730, 100, 580, "Hotel", [
        "-clientes: Cliente[]", "-habitaciones: Habitacion[]", "-reservaciones: Reservacion[]",
        "-totalClientes / totalHabitaciones / totalReservaciones: int", "-archivos: ArchivoManager"], [
        "+registrarCliente / modificarCliente / buscarCliente / eliminarCliente",
        "+registrarHabitacion(tipo, numero, precio) / buscarHabitacion",
        "+habitacionesDisponibles(entrada, salida[, tipo]): Habitacion[]",
        "+crearReservacion(...) / cancelarReservacion / buscarReservacion",
        "+checkIn(num): Reservacion", "+checkOut(num): Reservacion",
        "+reporteHabitaciones/Clientes/Reservaciones/Ingresos/Ocupacion",
        "+guardar(): void   +cargar(): boolean"], fill=BLANCO, borde=AZUL_B, tam=11.5)

    paquete(1440, 50, 480, 400, "paquete persistencia", VERDE, VERDE_B)
    am = caja_clase(L, 1470, 100, 420, "ArchivoManager", ["-carpeta: File"], [
        "+guardarClientes(Cliente[])", "+cargarClientes(): Cliente[]", "+guardarHabitaciones(Habitacion[])",
        "+cargarHabitaciones(): Habitacion[]", "+guardarReservaciones(Reservacion[])",
        "+cargarReservaciones(cs, hs): Reservacion[]", "+guardarFactura(num, texto): File",
        "+existenDatos(): boolean"], fill=BLANCO, borde=VERDE_B, tam=11.5)

    paquete(40, 520, 900, 560, "paquete modelo", MORADO, MORADO_B)
    nombres = [("Facturable", "interface"), ("Habitacion", "abstract"), ("HabitacionEstandar", ""),
               ("HabitacionDeluxe", ""), ("Suite", ""), ("Cliente", ""), ("Reservacion", ""),
               ("EstadoHabitacion", "enum"), ("EstadoReservacion", "enum"), ("ServicioExtra", "enum"), ("Temporada", "enum")]
    for i, (n, t) in enumerate(nombres):
        col, fila = i % 3, i // 3
        x, y = 70 + col * 290, 570 + fila * 120
        est = {"interface": "interface", "enum": "enumeration"}.get(t)
        caja_clase(L, x, y, 270, n, [], [], est, abstracta=(t == "abstract"), fill=BLANCO, borde=MORADO_B)

    paquete(1040, 520, 880, 560, "paquete excepciones", ROJO, ROJO_B)
    exc = ["ClienteNoEncontradoException", "HabitacionNoDisponibleException", "HabitacionNoEncontradaException",
           "ReservacionNoEncontradaException", "OperacionInvalidaException", "DatosInvalidosException"]
    for i, n in enumerate(exc):
        x, y = 1070 + (i % 2) * 420, 580 + (i // 2) * 100
        caja_clase(L, x, y, 400, n, [], [], None, fill=BLANCO, borde=ROJO_B, tam=11)
        L.texto(x + 200, y + 64, "extends " + ("RuntimeException" if n.startswith("Datos") else "Exception"), SANSI, 10.5, GRIS_B, "mm")
    L.texto(1480, 900, "Las 5 excepciones comprobadas se lanzan desde Hotel;", SANSI, 12, NEGRO, "mm")
    L.texto(1480, 920, "DatosInvalidosException la lanzan los setters del modelo.", SANSI, 12, NEGRO, "mm")

    # relaciones
    L.flecha([(330, 160), (300, 160)], "abierta", NEGRO)           # Menu usa Main? (Main crea Menu)
    L.flecha([(300, 140), (330, 140)], "abierta", NEGRO, True)
    L.flecha([(580, 200), (730, 200)], "abierta", NEGRO)            # Menu -> Hotel
    L.texto(655, 188, "usa", SANSI, 11, NEGRO, "mm")
    L.flecha([(1310, 200), (1470, 200)], "abierta", NEGRO)          # Hotel -> ArchivoManager
    L.texto(1390, 188, "usa", SANSI, 11, NEGRO, "mm")
    L.flecha([(850, 450), (850, 520)], "abierta", NEGRO)             # Hotel -> modelo
    L.texto(862, 470, "gestiona (arreglos)", SANSI, 11, NEGRO, "la")
    L.flecha([(1150, 450), (1150, 520)], "abierta", ROJO_B, True)    # Hotel lanza excepciones
    L.texto(1162, 470, "lanza", SANSI, 11, ROJO_B, "la")
    L.flecha([(1600, 450), (1600, 495), (500, 495), (500, 520)], "abierta", GRIS_B, True)  # AM -> modelo
    L.texto(1590, 483, "crea y lee objetos del modelo", SANSI, 11, GRIS_B, "ra")
    L.guardar(os.path.join(DEST, "uml_paquetes.png"))


# ================================================================= 3. Casos de uso
def uml_casos_uso():
    L = Lienzo(1400, 1130)
    titulo(L, "Diagrama de casos de uso — Sistema de Reservaciones del Hotel")
    L.rect(300, 50, 1060, 1060, fill=(250, 251, 253), borde=GRIS_B, grosor=1.8)
    L.texto(830, 72, "Sistema de Reservaciones del Hotel", SANSB, 14, NEGRO, "mm")
    ax, ay = 140, 560
    L.elipse(ax, ay - 50, 16, 16, BLANCO, NEGRO, 2)
    L.linea([(ax, ay - 34), (ax, ay + 20)], NEGRO, 2)
    L.linea([(ax - 30, ay - 15), (ax + 30, ay - 15)], NEGRO, 2)
    L.linea([(ax, ay + 20), (ax - 24, ay + 60)], NEGRO, 2)
    L.linea([(ax, ay + 20), (ax + 24, ay + 60)], NEGRO, 2)
    L.texto(ax, ay + 85, "Recepcionista", SANSB, 13, NEGRO, "mm")
    L.texto(ax, ay + 103, "(usuario del sistema)", SANSI, 11, GRIS_B, "mm")
    col = [
        ("Registrar cliente", AZUL), ("Modificar cliente", AZUL), ("Consultar / buscar cliente", AZUL),
        ("Eliminar cliente", AZUL), ("Registrar habitación", VERDE), ("Ver detalles de habitación", VERDE),
        ("Crear reservación", AMAR), ("Consultar disponibilidad", VERDE), ("Agregar servicio extra", AMAR),
        ("Cancelar reservación", AMAR), ("Consultar reservación", AMAR), ("Hacer check-in", MORADO),
        ("Hacer check-out", MORADO), ("Generar reportes", ROJO), ("Guardar información", ROJO)]
    X0, paso, y0 = 600, 66, 130
    ys = {}
    for i, (t, c) in enumerate(col):
        y = y0 + i * paso
        ys[t] = y
        L.elipse(X0, y, 140, 26, c, NEGRO, 1.5)
        L.texto_centrado(X0, y, t, SANS, 12.5)
        L.linea([(ax + 30, ay - 15), (X0 - 138, y)], GRIS_B, 1.1)
    # casos secundarios (derecha)
    yf = ys["Hacer check-out"]
    L.elipse(1100, yf, 130, 26, MORADO, NEGRO, 1.5); L.texto_centrado(1100, yf, "Generar factura", SANS, 12.5)
    L.flecha([(X0 + 140, yf), (1100 - 130, yf)], "abierta", NEGRO, True)
    L.texto((X0 + 140 + 970) / 2, yf - 12, "«include»", SANSI, 11, NEGRO, "mm")
    yc = ys["Guardar información"] + 66
    L.elipse(1100, ys["Guardar información"], 130, 26, ROJO, NEGRO, 1.5)
    L.texto_centrado(1100, ys["Guardar información"], "Cargar información\nal iniciar", SANS, 12)
    L.texto(1100, ys["Guardar información"] + 40, "(automático, al abrir el programa)", SANSI, 10.5, GRIS_B, "mm")
    # include: crear reservación -> consultar disponibilidad
    y1, y2 = ys["Crear reservación"], ys["Consultar disponibilidad"]
    L.flecha([(X0 + 100, y1 + 24), (X0 + 100, y2 - 24)], "abierta", NEGRO, True)
    L.texto(X0 + 112, (y1 + y2) / 2, "«include»", SANSI, 11, NEGRO, "la")
    # extend: agregar servicio extra -> crear reservación
    y3 = ys["Agregar servicio extra"]
    L.flecha([(X0 + 140, y3), (X0 + 210, y3), (X0 + 210, y1), (X0 + 138, y1)], "abierta", NEGRO, True)
    L.texto(X0 + 222, (y1 + y3) / 2, "«extend»", SANSI, 11, NEGRO, "la")
    L.guardar(os.path.join(DEST, "uml_casos_uso.png"))


# ================================================================ 4. Secuencia
def uml_secuencia():
    L = Lienzo(1700, 1160)
    titulo(L, "Diagrama de secuencia — Reservar, Check-in y Check-out")
    act = [("Recepcionista", 110), ("Menu", 360), ("Hotel", 640), ("Reservacion", 930), ("Habitacion", 1200), ("ArchivoManager", 1520)]
    for n, x in act:
        L.rect(x - 85, 50, 170, 34, fill=AZUL, borde=AZUL_B, radio=4)
        L.texto(x, 67, n, SANSB, 13, NEGRO, "mm")
        L.linea([(x, 84), (x, 1130)], GRIS_B, 1.2, True)
    X = dict(act)

    def msg(de, a, y, txt, retorno=False, auto=False):
        x1, x2 = X[de], X[a]
        if auto:
            L.linea([(x1, y), (x1 + 50, y), (x1 + 50, y + 22), (x1 + 4, y + 22)])
            L.punta([(x1 + 50, y + 22), (x1 + 4, y + 22)], "llena")
            L.texto(x1 + 58, y + 3, txt, SANS, 11.5, NEGRO)
            return
        L.flecha([(x1, y), (x2, y)], "abierta" if retorno else "llena", NEGRO, retorno)
        L.texto((x1 + x2) / 2, y - 9, txt, SANS, 11.5, NEGRO, "mm")

    def barra(a, y1, y2):
        L.rect(X[a] - 6, y1, 12, y2 - y1, fill=BLANCO, borde=NEGRO, grosor=1.2)

    def etiqueta(y, txt):
        L.rect(30, y, 1640, 24, fill=GRIS, borde=GRIS_B, grosor=1)
        L.texto(42, y + 12, txt, SANSB, 12, NEGRO, "lm")

    etiqueta(100, "1. Crear reservación")
    barra("Menu", 140, 300); barra("Hotel", 175, 290); barra("Reservacion", 225, 250)
    msg("Recepcionista", "Menu", 150, "opción 3 → 1 (cliente, fechas, habitación)")
    msg("Menu", "Hotel", 180, "crearReservacion(idCliente, nHab, entrada, salida, servicios)")
    msg("Hotel", "Hotel", 205, "buscarCliente() / buscarHabitacion()", auto=True)
    msg("Hotel", "Reservacion", 235, "new Reservacion(...)  [valida fechas]")
    msg("Hotel", "Hotel", 262, "estaDisponibleEn(hab, entrada, salida)", auto=True)
    msg("Hotel", "Menu", 292, "Reservacion (CONFIRMADA)", True)
    msg("Menu", "Recepcionista", 308, "✔ Reservación creada + costo estimado", True)

    etiqueta(335, "2. Check-in")
    barra("Menu", 375, 520); barra("Hotel", 405, 510); barra("Habitacion", 450, 470); barra("Reservacion", 480, 500)
    msg("Recepcionista", "Menu", 385, "opción 4 → nº de reservación")
    msg("Menu", "Hotel", 412, "checkIn(numero)")
    msg("Hotel", "Hotel", 430, "valida: CONFIRMADA, fecha ≤ hoy, hab. libre", auto=True)
    msg("Hotel", "Habitacion", 460, "setEstado(OCUPADA)")
    msg("Hotel", "Reservacion", 490, "setEstado(ACTIVA); cliente.setHospedado(true)")
    msg("Hotel", "Menu", 515, "Reservacion", True)
    msg("Menu", "Recepcionista", 530, "✔ Check-in realizado", True)

    etiqueta(560, "3. Check-out")
    barra("Menu", 600, 860); barra("Hotel", 630, 850); barra("Habitacion", 665, 685); barra("Reservacion", 700, 760); barra("ArchivoManager", 800, 830)
    msg("Recepcionista", "Menu", 610, "opción 5 → nº de reservación")
    msg("Menu", "Hotel", 637, "checkOut(numero)")
    msg("Hotel", "Hotel", 650, "valida: estado ACTIVA", auto=True)
    msg("Hotel", "Habitacion", 675, "setEstado(DISPONIBLE)")
    msg("Hotel", "Reservacion", 712, "setEstado(FINALIZADA)")
    msg("Hotel", "Reservacion", 740, "calcularCosto()  (Facturable)")
    msg("Reservacion", "Hotel", 758, "total = subtotal + IVU", True)
    msg("Hotel", "ArchivoManager", 810, "guardarFactura(num, generarFactura())")
    msg("ArchivoManager", "Hotel", 828, "factura_N.txt", True)
    msg("Hotel", "Menu", 845, "Reservacion finalizada", True)
    msg("Menu", "Recepcionista", 862, "✔ Check-out + factura en pantalla", True)

    etiqueta(900, "4. Guardar información (opción 7)")
    barra("Menu", 940, 1060); barra("Hotel", 965, 1050); barra("ArchivoManager", 985, 1040)
    msg("Recepcionista", "Menu", 950, "opción 7")
    msg("Menu", "Hotel", 972, "guardar()")
    msg("Hotel", "ArchivoManager", 998, "guardarClientes / Habitaciones / Reservaciones")
    msg("ArchivoManager", "Hotel", 1030, "clientes.txt, habitaciones.txt, reservaciones.txt", True)
    msg("Menu", "Recepcionista", 1075, "✔ Información guardada", True)
    L.guardar(os.path.join(DEST, "uml_secuencia.png"))


# ============================================================ Diagramas de flujo
def terminador(L, cx, cy, txt, w=210, h=44, fill=VERDE, borde=VERDE_B):
    L.rect(cx - w / 2, cy - h / 2, w, h, fill=fill, borde=borde, radio=h / 2)
    L.texto_centrado(cx, cy, txt, SANSB, 13)


def proceso(L, cx, cy, txt, w=330, h=52, fill=AZUL, borde=AZUL_B):
    L.rect(cx - w / 2, cy - h / 2, w, h, fill=fill, borde=borde, radio=3)
    L.texto_centrado(cx, cy, txt, SANS, 12.5)


def entrada_salida(L, cx, cy, txt, w=340, h=52):
    o = 22
    L.poligono([(cx - w / 2 + o, cy - h / 2), (cx + w / 2 + o, cy - h / 2), (cx + w / 2 - o, cy + h / 2), (cx - w / 2 - o, cy + h / 2)], AMAR, AMAR_B)
    L.texto_centrado(cx, cy, txt, SANS, 12.5)


def decision(L, cx, cy, txt, w=300, h=96):
    L.poligono([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)], MORADO, MORADO_B)
    L.texto_centrado(cx, cy, txt, SANS, 12)


def flujo_principal():
    L = Lienzo(1100, 1110)
    titulo(L, "Diagrama de flujo — programa principal")
    cx = 380
    terminador(L, cx, 70, "INICIO")
    proceso(L, cx, 160, "Leer argumentos\n(carpeta de datos, --eco)", w=300)
    decision(L, cx, 280, "¿Existen archivos\nde datos previos?", w=300)
    proceso(L, cx - 20 - 190, 400, "Cargar clientes,\nhabitaciones y\nreservaciones (.txt)", w=210, h=64)
    proceso(L, cx + 20 + 190, 400, "Crear inventario\ninicial de 8\nhabitaciones", w=210, h=64)
    entrada_salida(L, cx, 520, "Mostrar menú principal (1–8)")
    entrada_salida(L, cx, 610, "Leer opción del usuario")
    decision(L, cx, 720, "¿Opción = 8?", w=240, h=84)
    decision(L, cx, 840, "¿Opción entre\n1 y 7?", w=250, h=90)
    proceso(L, cx, 970, "Ejecutar módulo:\n1 Clientes · 2 Habitaciones · 3 Reservaciones\n4 Check-in · 5 Check-out · 6 Reportes · 7 Guardar", w=420, h=70)
    proceso(L, cx + 360, 840, "Mostrar\n«Opción inválida»", w=180, h=56, fill=ROJO, borde=ROJO_B)
    entrada_salida(L, cx + 360, 720, "¿Guardar antes\nde salir? (s/n)", w=210, h=56)
    proceso(L, cx + 360, 610, "Si responde «s»:\nguardar en .txt", w=200, h=56)
    terminador(L, cx + 360, 520, "FIN", w=130, fill=ROJO, borde=ROJO_B)
    # flechas
    L.flecha([(cx, 92), (cx, 134)])
    L.flecha([(cx, 186), (cx, 232)])
    L.flecha([(cx - 150, 280), (cx - 210, 280), (cx - 210, 368)]); L.texto(cx - 195, 268, "Sí", SANSB, 12, VERDE_B, "mm")
    L.flecha([(cx + 150, 280), (cx + 210, 280), (cx + 210, 368)]); L.texto(cx + 195, 268, "No", SANSB, 12, ROJO_B, "mm")
    L.linea([(cx - 210, 432), (cx - 210, 470), (cx, 470)]); L.linea([(cx + 210, 432), (cx + 210, 470), (cx, 470)])
    L.flecha([(cx, 470), (cx, 494)])
    L.flecha([(cx, 546), (cx, 584)])
    L.flecha([(cx, 636), (cx, 678)])
    L.flecha([(cx + 120, 720), (cx + 236, 720)]); L.texto(cx + 150, 708, "Sí", SANSB, 12, VERDE_B, "mm")
    L.flecha([(cx, 762), (cx, 795)]); L.texto(cx + 16, 778, "No", SANSB, 12, ROJO_B, "mm")
    L.flecha([(cx + 360, 692), (cx + 360, 638)])
    L.flecha([(cx + 360, 582), (cx + 360, 542)])
    L.flecha([(cx, 885), (cx, 935)]); L.texto(cx + 16, 912, "Sí", SANSB, 12, VERDE_B, "mm")
    L.flecha([(cx + 125, 840), (cx + 270, 840)]); L.texto(cx + 150, 828, "No", SANSB, 12, ROJO_B, "mm")
    # retorno al menú (bucle)
    L.linea([(cx, 1005), (cx, 1060), (40, 1060), (40, 520)]); L.flecha([(40, 520), (cx - 195, 520)])
    L.linea([(cx + 360, 868), (cx + 360, 1060)], punteada=False); L.linea([(cx + 360, 1060), (cx, 1060)])
    L.texto(60, 1040, "vuelve al menú", SANSI, 11, GRIS_B)
    L.guardar(os.path.join(DEST, "flujo_principal.png"))


def flujo_reservacion():
    L = Lienzo(1260, 1740)
    titulo(L, "Diagrama de flujo — reservación, check-in y check-out")
    cx = 380
    y = 70
    paso = 108
    terminador(L, cx, y, "INICIO")
    seq = [
        ("io", "Leer n.º de cliente"),
        ("dec", "¿El cliente\nexiste?", "ClienteNoEncontradoException"),
        ("io", "Leer fecha de entrada\ny fecha de salida"),
        ("dec", "¿Salida posterior a la\nentrada y entrada ≥ hoy?", "DatosInvalidos /\nOperacionInvalida"),
        ("proc", "Mostrar habitaciones sin\nreservaciones que choquen"),
        ("io", "Leer habitación y servicios extra"),
        ("dec", "¿La habitación sigue\nlibre en esas fechas?", "HabitacionNoDisponible-\nException"),
        ("proc", "Crear Reservacion (CONFIRMADA)\ny calcular costo estimado"),
        ("dec", "CHECK-IN: ¿CONFIRMADA, fecha\nde entrada ≤ hoy y habitación libre?", "OperacionInvalida /\nHabitacionNoDisponible"),
        ("proc", "Habitación → OCUPADA\nCliente → hospedado · Reserva → ACTIVA"),
        ("dec", "CHECK-OUT: ¿la reservación\nestá ACTIVA?", "OperacionInvalidaException"),
        ("proc", "Habitación → DISPONIBLE · Reserva → FINALIZADA\nCalcular costo total (noches, temporada,\ndescuento, servicios, IVU)"),
        ("proc", "Guardar factura en datos/facturas/\ny mostrarla en pantalla"),
    ]
    prev = y + 22
    prev_tipo = None
    for i, item in enumerate(seq, 1):
        yy = y + i * paso
        tipo, txt = item[0], item[1]
        if tipo == "io":
            entrada_salida(L, cx, yy, txt, w=330); top, bot = yy - 26, yy + 26
        elif tipo == "proc":
            h = 52 if txt.count("\n") < 2 else 72
            proceso(L, cx, yy, txt, w=470 if "\n" in txt else 330, h=h); top, bot = yy - h / 2, yy + h / 2
        else:
            decision(L, cx, yy, txt, w=380, h=100); top, bot = yy - 50, yy + 50
            ex = cx + 360
            L.flecha([(cx + 190, yy), (ex - 100, yy)], "llena")
            L.texto(cx + 215, yy - 12, "No", SANSB, 12, ROJO_B, "mm")
            proceso(L, ex, yy, item[2], w=200, h=52, fill=ROJO, borde=ROJO_B)
            L.texto(ex, yy + 40, "→ muestra el error y\nvuelve al menú", SANSI, 10.5, GRIS_B, "mm")
        L.flecha([(cx, prev), (cx, top - 0)])
        if prev_tipo == "dec":
            L.texto(cx + 16, top - 14, "Sí", SANSB, 12, VERDE_B, "mm")
        prev_tipo = tipo
        prev = bot
    yy = y + (len(seq) + 1) * paso - 10
    terminador(L, cx, yy, "FIN", w=150, fill=ROJO, borde=ROJO_B)
    L.flecha([(cx, prev), (cx, yy - 22)])
    L.guardar(os.path.join(DEST, "flujo_reservacion.png"))


def flujo_costo():
    L = Lienzo(1450, 1130)
    titulo(L, "Diagrama de flujo — algoritmo de cálculo del costo total")
    cx = 330
    terminador(L, cx, 70, "INICIO")
    entrada_salida(L, cx, 160, "Recibir reservación\n(habitación, fechas, servicios)")
    proceso(L, cx, 250, "noche = fechaEntrada;  subtotal = 0", w=360)
    decision(L, cx, 360, "¿noche anterior a\nfechaSalida?", w=280, h=90)
    # cuerpo del ciclo (derecha)
    decision(L, 900, 360, "¿El mes de la noche es\nene, jun, jul o dic?", w=300, h=96)
    proceso(L, 900, 480, "subtotal += precio × 1.20\n(temporada ALTA)", w=240, h=56, fill=ROJO, borde=ROJO_B)
    proceso(L, 1230, 480, "subtotal += precio × 1.00\n(temporada BAJA)", w=240, h=56, fill=VERDE, borde=VERDE_B)
    proceso(L, 1065, 600, "noche = noche + 1 día", w=230)
    # salida del ciclo (izquierda, hacia abajo)
    proceso(L, cx, 500, "descuento = subtotal × habitacion\n.getDescuentoEstadia(noches)\n(Estándar 0% · Deluxe 5% ≥5n · Suite 10% ≥7n)", w=440, h=72)
    proceso(L, cx, 610, "servicios = suma de los precios\nde los servicios extra elegidos", w=380)
    proceso(L, cx, 705, "subtotal = subtotal − descuento + servicios", w=420)
    proceso(L, cx, 790, "impuesto = subtotal × 0.115  (IVU)", w=360)
    proceso(L, cx, 875, "total = subtotal + impuesto", w=340)
    entrada_salida(L, cx, 965, "Devolver total (calcularCosto)")
    terminador(L, cx, 1050, "FIN", w=150, fill=ROJO, borde=ROJO_B)
    # flechas lineales
    L.flecha([(cx, 92), (cx, 134)]); L.flecha([(cx, 186), (cx, 224)]); L.flecha([(cx, 276), (cx, 315)])
    L.flecha([(cx, 405), (cx, 464)]); L.texto(cx + 16, 435, "No", SANSB, 12, ROJO_B, "mm")
    for y1, y2 in ((536, 584), (636, 679), (731, 764), (816, 849), (901, 939), (991, 1028)):
        L.flecha([(cx, y1), (cx, y2)])
    # ciclo
    L.flecha([(cx + 140, 360), (750, 360)]); L.texto(cx + 270, 348, "Sí", SANSB, 12, VERDE_B, "mm")
    L.flecha([(900, 408), (900, 452)]); L.texto(916, 430, "Sí", SANSB, 12, VERDE_B, "la")
    L.linea([(1050, 360), (1230, 360)]); L.flecha([(1230, 360), (1230, 452)])
    L.texto(1140, 348, "No", SANSB, 12, ROJO_B, "mm")
    L.linea([(900, 508), (900, 550), (1230, 550), (1230, 508)])
    L.flecha([(1065, 550), (1065, 578)])
    L.linea([(1065, 622), (1065, 690), (1400, 690), (1400, 285), (cx, 285)])
    L.flecha([(cx, 285), (cx, 314)])
    L.texto(1240, 678, "repite para la siguiente noche", SANSI, 11, GRIS_B, "mm")
    L.guardar(os.path.join(DEST, "flujo_costo.png"))


if __name__ == "__main__":
    uml_modelo(); uml_arquitectura(); uml_casos_uso(); uml_secuencia()
    flujo_principal(); flujo_reservacion(); flujo_costo()
    print("diagramas generados en", DEST)
