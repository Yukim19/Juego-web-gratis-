# -*- coding: utf-8 -*-
# Contenido del informe (se ejecuta dentro de informe.py)
estilo_base()
encabezado_pie()

SRC = [f for f in glob.glob(os.path.join(RAIZ, "src", "**", "*.java"), recursive=True)]
TST = [f for f in glob.glob(os.path.join(RAIZ, "test", "**", "*.java"), recursive=True)]
LOC_SRC = sum(loc(os.path.relpath(f, RAIZ)) for f in SRC)
LOC_TST = sum(loc(os.path.relpath(f, RAIZ)) for f in TST)

# ===================================================================== PORTADA
for _ in range(3):
    P("")
P("Universidad Interamericana de Puerto Rico", centrado=True, tam=16, color=GRIS, negrita=True, espacio=0)
P("Recinto de Fajardo", centrado=True, tam=14, color=GRIS, espacio=40)
P("PROYECTO FINAL", centrado=True, tam=30, color=AZUL, negrita=True, espacio=8)
P("Sistema de Gestión de Reservaciones para un Hotel", centrado=True, tam=22, color=AZUL, negrita=True, espacio=28)
P("Curso COMP 2400: Programación Orientada a Objetos en Java", centrado=True, tam=14, espacio=4)
P("Avalúo de curso — Competencia: diseñar e implementar programas en lenguajes de alto nivel", centrado=True, tam=11, color=GRIS, espacio=50)
T(["Datos del proyecto", ""], [
    ["**Estudiante**", "Juan M. Cardona Montañez"],
    ["**Número de estudiante**", "[escribir aquí]"],
    ["**Profesor(a)**", "[escribir aquí]"],
    ["**Fecha de entrega**", FECHA_ENTREGA],
    ["**Lenguaje / IDE**", "Java 17 (compatible desde Java 11) · IntelliJ IDEA"],
], anchos=[2.0, 4.2], tam=11)
P("")
P("Metodología Orientada a Objetos aplicada mediante el Lenguaje Unificado de Modelado (UML)", centrado=True, cursiva=True, color=GRIS)

# ===================================================================== CONTENIDO
H1("Contenido")
indice = [
    "1. Definición del proyecto — objetivos del programa y requisitos del usuario",
    "2. Diseño del programa — diagramas de flujo, UML y especificaciones técnicas",
    "3. Análisis de datos — recopilación, tabla IPO y procesamiento de datos",
    "4. Desarrollo del código — codificación, aplicación de POO y capturas del código",
    "5. Pruebas — de unidad, de integración y de sistema",
    "6. Documentación del programa — manual técnico y manual de usuario",
    "7. Implementación y funcionalidad — configuración y puesta en marcha",
    "8. Cumplimiento de la rúbrica y de los requisitos del enunciado",
    "9. Conclusiones",
    "Anexo A. Lista completa de pruebas automatizadas",
    "Anexo B. Estructura de archivos del proyecto entregado",
]
for i in indice:
    P(i, espacio=3)
P("")
P("**Cómo leer este documento.** Las secciones 1 a 7 siguen, en orden, las siete etapas de documentación que pide "
  "el avalúo de curso. La sección 8 es una tabla que indica en qué parte del documento (o del código) se cumple "
  "cada punto de la rúbrica y cada requisito del enunciado.")
nota("Sobre las capturas: las imágenes de consola de este documento son la salida REAL del programa, guardada en "
     "archivos de texto (carpeta docs/salidas) y dibujada como imagen con la misma información; las capturas de código "
     "provienen de los archivos fuente reales (con sus números de línea). Todo se regenera con los scripts de docs/herramientas.")

# ============================================================ 1. DEFINICIÓN
H1("1. Definición del proyecto")
H2("1.1 Descripción general")
P("Un hotel desea automatizar la administración de sus habitaciones y reservaciones. El sistema desarrollado es una "
  "aplicación de consola en Java que permite registrar clientes, administrar habitaciones, realizar y cancelar "
  "reservaciones, hacer check-in y check-out, consultar la disponibilidad y generar reportes. Toda la información se "
  "guarda en archivos de texto, de modo que los datos permanecen entre una ejecución y otra.")
P("El proyecto se desarrolló aplicando los principios de la Programación Orientada a Objetos y se documentó con UML. "
  f"Consta de **{len(SRC)} archivos fuente** ({LOC_SRC:,} líneas) y **{len(TST)} clases de prueba** ({LOC_TST:,} líneas) "
  f"con **{TOTAL_OK} pruebas automatizadas**.".replace(",", ","))

H2("1.2 Objetivos del programa")
P("**Propósito.** Que el personal de recepción del hotel pueda gestionar de forma ordenada, rápida y sin errores de "
  "disponibilidad todo el ciclo de una estadía: desde que se registra al huésped hasta que paga su factura.")
P("**Objetivos específicos:**", espacio=2)
B([
    "Mantener un registro de clientes con número, nombre completo, teléfono y correo electrónico (alta, modificación, consulta y baja).",
    "Mantener un inventario de habitaciones de tres tipos (Estándar, Deluxe y Suite) con número, precio por noche y estado (Disponible u Ocupada).",
    "Crear, cancelar y consultar reservaciones, impidiendo que una misma habitación se reserve dos veces en fechas que se solapan.",
    "Registrar el check-in (la habitación pasa a «Ocupada» y el cliente queda como hospedado) y el check-out (la habitación vuelve a «Disponible» y se genera el costo total).",
    "Generar reportes de habitaciones, clientes y reservaciones.",
    "Guardar y recuperar la información en archivos de texto (clientes.txt, habitaciones.txt y reservaciones.txt).",
    "Demostrar el dominio de los conceptos de POO que exige el curso (ver 1.3).",
])
P("**Resultados esperados:**", espacio=2)
B([
    "Un programa ejecutable desde IntelliJ IDEA o desde la consola, con un menú de 8 opciones, que no se cierra ante errores del usuario (los errores se explican con mensajes claros).",
    "Datos persistentes y recuperables entre ejecuciones.",
    "Facturas con el desglose del costo (habitación, descuentos, servicios e impuesto).",
    f"Código documentado con Javadoc y verificado por {TOTAL_OK} pruebas automatizadas que pasan al 100 %.",
    "Documentación completa: UML, diagramas de flujo, tabla IPO, manual técnico y manual de usuario.",
])

H2("1.3 Objetivos de aprendizaje (conceptos de POO) y dónde se evidencian")
poo = [
    ["Clases y objetos", "Cliente, Habitacion, Reservacion, Hotel…", "Hotel.registrarCliente crea objetos Cliente; Hotel guarda objetos en arreglos."],
    ["Encapsulación", "Todas las clases", f"Atributos private; getters/setters con validación (p. ej. Cliente.setNombre, línea {linea('src/modelo/Cliente.java','public void setNombre')})."],
    ["Constructores", "Cliente, Habitacion y subclases, Reservacion", "Constructor vacío, parcial y completo en Cliente; constructores (numero) y (numero, precio) en cada habitación."],
    ["Sobrecarga de métodos", "Habitacion, Hotel, Reservacion", "calcularCostoEstadia(int) / (int, double); habitacionesDisponibles(2 y 3 parámetros); crearReservacion(sin/con servicios); registrarHabitacion(String…) / (Habitacion)."],
    ["Herencia", "HabitacionEstandar, HabitacionDeluxe, Suite", "extends Habitacion; reutilizan atributos, getters, validación y cálculo de costos."],
    ["Polimorfismo", "Habitacion[] y Habitacion h", "h.mostrarDetalles() y h.getDescuentoEstadia(n) ejecutan la versión de cada subtipo; el mismo arreglo guarda los tres tipos."],
    ["Clases abstractas", "Habitacion", "abstract class con 4 métodos abstractos (mostrarDetalles, getTipo, getCaracteristicas, getCapacidad)."],
    ["Interfaces", "Facturable", "Implementada por Habitacion (costo de una noche) y por Reservacion (costo total)."],
    ["Composición", "Reservacion", "Contiene un Cliente, una Habitacion y una lista de ServicioExtra."],
    ["Arreglos de objetos", "Hotel", "Cliente[], Habitacion[] y Reservacion[] que crecen con Arrays.copyOf."],
    ["Manejo de excepciones", "paquete excepciones", "6 excepciones personalizadas (el enunciado pide 2) lanzadas por el modelo y el servicio y atrapadas en el menú."],
    ["Persistencia en texto", "ArchivoManager", "BufferedReader/FileReader y BufferedWriter/FileWriter; un registro por línea."],
]
T(["Concepto", "Clases", "Evidencia en el código"], poo, anchos=[1.35, 1.8, 3.35], titulo="Conceptos de POO exigidos y su evidencia")

H2("1.4 Requisitos del usuario")
P("**Usuario del sistema:** el/la recepcionista del hotel, que usa el programa desde la consola con el teclado. "
  "Los requisitos salen del enunciado del proyecto (módulos 1 a 5) y se complementan con extensiones propias.")
rf = [
    ["RF-01", "Registrar clientes con número (automático), nombre completo, teléfono y correo.", "Módulo 1", "Obligatorio"],
    ["RF-02", "Modificar la información de un cliente.", "Módulo 1", "Obligatorio"],
    ["RF-03", "Consultar un cliente por su número.", "Módulo 1", "Obligatorio"],
    ["RF-04", "Eliminar un cliente (no permitido si tiene reservaciones vigentes).", "Módulo 1", "Obligatorio"],
    ["RF-05", "Registrar habitaciones Estándar, Deluxe y Suite con número, precio y estado.", "Módulo 2", "Obligatorio"],
    ["RF-06", "Ver los detalles de una habitación según su tipo (camas, balcón, aire, sala, cocina).", "Módulo 2", "Obligatorio"],
    ["RF-07", "Crear una reservación (número, cliente, habitación, fecha de entrada y de salida).", "Módulo 3", "Obligatorio"],
    ["RF-08", "Cancelar una reservación.", "Módulo 3", "Obligatorio"],
    ["RF-09", "Consultar una reservación.", "Módulo 3", "Obligatorio"],
    ["RF-10", "Mostrar la disponibilidad del hotel para un rango de fechas.", "Módulo 3", "Obligatorio"],
    ["RF-11", "Check-in: la habitación pasa a «Ocupada» y el cliente queda registrado como hospedado.", "Módulo 4", "Obligatorio"],
    ["RF-12", "Check-out: la habitación vuelve a «Disponible» y se genera el costo total.", "Módulo 4", "Obligatorio"],
    ["RF-13", "Reporte de habitaciones (habitación, tipo, estado, precio).", "Módulo 5", "Obligatorio"],
    ["RF-14", "Reporte de clientes (ID, nombre, teléfono).", "Módulo 5", "Obligatorio"],
    ["RF-15", "Reporte de reservaciones (reservación, cliente, habitación, fechas).", "Módulo 5", "Obligatorio"],
    ["RF-16", "Guardar y cargar la información en archivos de texto.", "Persistencia", "Obligatorio"],
    ["RF-17", "Menú principal con las 8 opciones indicadas.", "Menú", "Obligatorio"],
    ["RF-E1", "Servicios extra por reservación (desayuno, spa, lavandería, transporte).", "Extensión", "Extra"],
    ["RF-E2", "Tarifa por temporada: recargo del 20 % en dic., ene., jun. y jul.", "Extensión", "Extra"],
    ["RF-E3", "Descuento por estadía larga (Deluxe 5 % desde 5 noches; Suite 10 % desde 7) e impuesto IVU 11.5 %.", "Extensión", "Extra"],
    ["RF-E4", "Factura en pantalla y en archivo de texto al hacer check-out.", "Extensión", "Extra"],
    ["RF-E5", "Reportes adicionales: ingresos por tipo de habitación y ocupación actual.", "Extensión", "Extra"],
    ["RF-E6", "Búsqueda de clientes por nombre y consulta de habitaciones libres por fechas y tipo.", "Extensión", "Extra"],
    ["RF-E7", "Pruebas automatizadas (JUnit 5), Javadoc y modo --eco para ejecutar el programa con un archivo de entradas.", "Extensión", "Extra"],
]
T(["ID", "Requisito funcional", "Origen", "Tipo"], rf, anchos=[0.6, 4.2, 0.9, 0.8], titulo="Requisitos funcionales")
rnf = [
    ["RNF-01 Usabilidad", "Menús numerados en español; los mensajes de error indican qué falló y cómo corregirlo."],
    ["RNF-02 Robustez", "Ninguna entrada del usuario (letras en lugar de números, fechas mal escritas, opciones inexistentes) cierra el programa."],
    ["RNF-03 Integridad de datos", "Validación en los setters; una modificación inválida no deja el objeto a medias; no hay dobles reservas."],
    ["RNF-04 Persistencia", "Datos en texto plano legible, un registro por línea, campos separados por «|»."],
    ["RNF-05 Portabilidad", "Funciona en Windows, macOS y Linux con Java 11 o superior; no requiere librerías externas para ejecutarse."],
    ["RNF-06 Mantenibilidad", "Paquetes separados por responsabilidad, Javadoc, pruebas automatizadas y UML actualizado."],
    ["RNF-07 Rendimiento", "Búsquedas lineales sobre arreglos: suficiente para un hotel pequeño o mediano (cientos de registros)."],
]
T(["Requisito no funcional", "Descripción"], rnf, anchos=[1.8, 4.7], titulo="Requisitos no funcionales")
rn = [
    ["RN-01", "Una habitación no puede tener dos reservaciones vigentes (confirmadas o activas) cuyas fechas se solapen. El día de salida queda libre para el siguiente huésped."],
    ["RN-02", "La fecha de salida debe ser posterior a la de entrada, y la entrada no puede estar en el pasado."],
    ["RN-03", "El check-in solo se permite para reservaciones confirmadas, desde la fecha de entrada y con la habitación libre."],
    ["RN-04", "El check-out solo se permite para reservaciones activas."],
    ["RN-05", "Solo se pueden cancelar reservaciones confirmadas."],
    ["RN-06", "No se puede eliminar un cliente con reservaciones vigentes."],
    ["RN-07", "Costo = Σ (precio de cada noche × factor de temporada) − descuento por estadía larga + servicios extra; luego se suma el 11.5 % de IVU."],
    ["RN-08", "Precios base: Estándar $85, Deluxe $140, Suite $250 por noche (se pueden cambiar al registrar la habitación)."],
]
T(["ID", "Regla de negocio"], rn, anchos=[0.7, 5.8], titulo="Reglas de negocio")

# ============================================================== 2. DISEÑO
H1("2. Diseño del programa")
H2("2.1 Diagramas de flujo (flowcharts)")
P("Los diagramas siguen la notación estándar: óvalos para inicio y fin, rectángulos para procesos, paralelogramos para "
  "entradas y salidas y rombos para decisiones. Se presentan tres: el flujo general del programa, el flujo de una "
  "estadía (reservación, check-in y check-out) y el algoritmo que calcula el costo.")
IMG(os.path.join(DIAG, "flujo_principal.png"), "Flujo de control del programa principal (Main y Menu).", ancho=5.6, alto_max=7.6)
P("El programa arranca leyendo la carpeta de datos, carga los archivos si existen (o crea el inventario inicial de 8 "
  "habitaciones), y entra en un ciclo que muestra el menú, lee la opción y ejecuta el módulo elegido hasta que el usuario "
  "escribe 8. Al salir pregunta si desea guardar.")
IMG(os.path.join(DIAG, "flujo_reservacion.png"), "Flujo de una estadía: crear reservación, check-in y check-out, con las excepciones que puede lanzar cada paso.", ancho=5.4, alto_max=8.4)
IMG(os.path.join(DIAG, "flujo_costo.png"), "Algoritmo de cálculo del costo total de una reservación (Reservacion.calcularCosto).", ancho=6.2, alto_max=7.8)

H2("2.2 Diagramas UML")
P("Se usan cuatro diagramas UML que muestran la estructura estática (clases y paquetes) y el comportamiento (casos de uso y secuencia).")
H3("Diagrama de casos de uso")
IMG(os.path.join(DIAG, "uml_casos_uso.png"), "Casos de uso del sistema. El único actor es el recepcionista.", ancho=6.0, alto_max=8.2)
H3("Diagrama de clases del paquete modelo")
IMG(os.path.join(DIAG, "uml_clases_modelo.png"), "Clases, atributos, métodos, relaciones, herencia e interfaz del paquete modelo.", ancho=6.5, alto_max=8.3)
P("**Lectura del diagrama.** `Habitacion` es abstracta (cursiva) y realiza la interfaz `Facturable`; `HabitacionEstandar`, "
  "`HabitacionDeluxe` y `Suite` la heredan. `Reservacion` también realiza `Facturable` y se compone de un `Cliente` y una "
  "`Habitacion` (rombo negro). Las enumeraciones guardan los estados, los servicios extra y las temporadas.".replace("`", ""))
H3("Diagrama de paquetes y dependencias")
IMG(os.path.join(DIAG, "uml_paquetes.png"), "Arquitectura por paquetes: principal → servicio → modelo / persistencia, y excepciones.", ancho=6.5, alto_max=8.0)
P("La dependencia va en una sola dirección: la interfaz de consola (principal) usa la lógica de negocio (servicio), que "
  "usa el modelo y la persistencia. Ninguna clase del modelo conoce al menú ni a los archivos.")
H3("Diagrama de secuencia")
IMG(os.path.join(DIAG, "uml_secuencia.png"), "Secuencia de mensajes: crear reservación, check-in, check-out y guardar.", ancho=6.5, alto_max=8.3)

H2("2.3 Especificaciones técnicas")
esp = [
    ["Lenguaje", "Java. Se usa Java 11 como mínimo (String.repeat/isBlank); se desarrolló y probó con JDK 21 y el proyecto de IntelliJ está configurado para JDK 17."],
    ["IDE", "IntelliJ IDEA (el proyecto incluye hotel.iml y la carpeta .idea con las configuraciones de ejecución «Main» y «Todas las pruebas»)."],
    ["Interfaz", "Consola (texto), con entrada por java.util.Scanner."],
    ["Persistencia", "Archivos de texto plano en la carpeta datos/: clientes.txt, habitaciones.txt, reservaciones.txt y facturas/factura_N.txt. Clases: FileReader, FileWriter, BufferedReader y BufferedWriter."],
    ["API estándar usada", "java.time (LocalDate, ChronoUnit), java.io, java.util (Arrays, List, ArrayList, Scanner), expresiones regulares para validar."],
    ["Pruebas", "JUnit 5 (Jupiter) 1.10.2, incluido como lib/junit-console.jar (no requiere Maven ni internet)."],
    ["Documentación", "Javadoc (carpeta docs/javadoc), UML y diagramas de flujo (docs/diagramas)."],
    ["Control de versiones", "Git."],
    ["Codificación", "UTF-8 (acentos y la letra ñ en código, datos y consola)."],
    ["Dependencias externas", "Ninguna para ejecutar el programa. JUnit solo se necesita para las pruebas."],
    ["Sistemas operativos", "Windows, macOS y Linux (scripts .bat y .sh incluidos)."],
]
T(["Aspecto", "Especificación"], esp, anchos=[1.5, 5.0], titulo="Especificaciones técnicas")
P("**Estructura de paquetes** (la sugerida por el enunciado, más el paquete servicio):", espacio=2)
CODE("""hotel/
├── src/
│   ├── modelo/         Cliente, Habitacion, HabitacionEstandar, HabitacionDeluxe, Suite,
│   │                   Reservacion, Facturable, EstadoHabitacion, EstadoReservacion,
│   │                   ServicioExtra, Temporada
│   ├── excepciones/    ClienteNoEncontradoException, HabitacionNoDisponibleException,
│   │                   HabitacionNoEncontradaException, ReservacionNoEncontradaException,
│   │                   OperacionInvalidaException, DatosInvalidosException
│   ├── persistencia/   ArchivoManager
│   ├── servicio/       Hotel   (lógica de negocio y arreglos de objetos)
│   └── principal/      Main, Menu
├── test/               pruebas JUnit (unidad, integración y sistema)
├── lib/                junit-console.jar
├── datos/              clientes.txt, habitaciones.txt, reservaciones.txt, facturas/
└── docs/               este informe, UML, capturas, Javadoc""")
nota("Nota de diseño: el enunciado muestra los atributos de Habitacion como «protected», pero también exige que todas las clases "
     "tengan atributos privados. Se priorizó la encapsulación: los atributos son private y las subclases los usan mediante getters.")

# ============================================================ 3. ANÁLISIS DE DATOS
H1("3. Análisis de datos")
H2("3.1 Recopilación de datos")
P("Se identificaron las siguientes fuentes de datos que el programa necesita:")
fuentes = [
    ["Teclado (usuario)", "Datos del cliente, tipo/número/precio de habitación, fechas, números de reservación, servicios extra y opciones del menú.", "Entrada"],
    ["Archivos de texto", "clientes.txt, habitaciones.txt y reservaciones.txt: estado guardado del hotel.", "Entrada y salida"],
    ["Catálogo interno (constantes)", "Precios base por tipo, descuentos por estadía, precios de los servicios extra, meses de temporada alta (20 %) e IVU (11.5 %).", "Datos de configuración"],
    ["Reloj del sistema", "Fecha de hoy (LocalDate.now()) para validar reservaciones y check-in.", "Entrada"],
    ["Salida del programa", "Pantalla (menús, reportes, factura) y facturas/factura_N.txt.", "Salida"],
]
T(["Fuente", "Datos que aporta", "Rol"], fuentes, anchos=[1.5, 4.0, 1.0], titulo="Fuentes de datos")
P("**Formato de los archivos de persistencia.** Cada línea es un registro; los campos van separados por el carácter «|» "
  "(que la validación no permite escribir en los nombres). Ejemplo real generado por el programa:", espacio=2)
fmt = [
    ["clientes.txt", "id|nombre|teléfono|correo|hospedado"],
    ["habitaciones.txt", "tipo|número|precio|estado"],
    ["reservaciones.txt", "número|idCliente|númeroHab|entrada|salida|estado|servicios|costoFinal"],
]
T(["Archivo", "Campos"], fmt, anchos=[1.6, 4.9], titulo="Estructura de cada archivo")
CODE("$ cat datos/clientes.txt\n" + leer(os.path.join(RAIZ, "docs/datos_ejemplo/clientes.txt")).rstrip() + "\n\n$ cat datos/reservaciones.txt\n"
     + leer(os.path.join(RAIZ, "docs/datos_ejemplo/reservaciones.txt")).rstrip())
P("Al cargar, el programa reconecta cada reservación con su objeto Cliente y su objeto Habitacion (composición) usando "
  "los números guardados, y recalcula los contadores para no repetir números de cliente ni de reservación. Una línea "
  "corrupta produce un mensaje con el número de línea en lugar de cerrar el programa.")

H2("3.2 Tabla de entradas, procesos y salidas (IPO)")
ipo = [
    ["Registrar cliente", "Nombre, teléfono, correo", "Valida cada dato (longitud, caracteres, formato de correo); asigna el siguiente número; guarda el objeto en el arreglo Cliente[] (lo agranda si está lleno).", "Mensaje con el cliente registrado, o el motivo del rechazo."],
    ["Modificar cliente", "Número + nuevos datos", "Busca el cliente; valida los datos nuevos en un objeto temporal; solo si todo es válido los aplica.", "Cliente actualizado o error (no encontrado / dato inválido)."],
    ["Consultar / buscar cliente", "Número, o texto del nombre", "Búsqueda lineal por número; o por nombre sin distinguir mayúsculas.", "Datos del cliente (o lista) / ClienteNoEncontradoException."],
    ["Eliminar cliente", "Número + confirmación", "Verifica que no tenga reservaciones vigentes; desplaza los elementos del arreglo.", "Cliente eliminado o motivo del rechazo."],
    ["Registrar habitación", "Tipo, número, precio (0 = base)", "Crea el subtipo correcto (Estándar/Deluxe/Suite); rechaza números repetidos.", "Habitación registrada o error."],
    ["Ver detalles", "Número de habitación", "Polimorfismo: llama a mostrarDetalles() del subtipo.", "Precio, estado, capacidad, comodidades y promoción."],
    ["Disponibilidad", "Fecha de entrada y de salida (opcional: tipo)", "Para cada habitación revisa si alguna reservación vigente se solapa con el rango.", "Lista de habitaciones libres."],
    ["Crear reservación", "N.º de cliente, fechas, habitación, servicios extra", "Valida cliente, habitación y fechas; comprueba disponibilidad; crea Reservacion (composición) con número consecutivo; calcula costo estimado.", "Reservación CONFIRMADA y costo estimado; o excepción."],
    ["Cancelar reservación", "N.º de reservación", "Solo si está CONFIRMADA; cambia el estado a CANCELADA (libera las fechas).", "Reservación cancelada o error."],
    ["Check-in", "N.º de reservación", "Verifica estado, fecha y habitación libre; habitación → OCUPADA; cliente → hospedado; reserva → ACTIVA.", "Confirmación del check-in o error."],
    ["Check-out", "N.º de reservación", "Verifica ACTIVA; habitación → DISPONIBLE; calcula el costo total (noches, temporada, descuento, servicios, IVU); reserva → FINALIZADA; guarda la factura.", "Factura en pantalla y en factura_N.txt."],
    ["Reportes", "Tipo de reporte", "Recorre los arreglos y formatea las columnas; para ingresos suma el costo final de las estadías finalizadas.", "Reporte de habitaciones, clientes, reservaciones, ingresos u ocupación."],
    ["Guardar / cargar", "Carpeta de datos", "Escribe/lee un registro por línea con BufferedWriter/BufferedReader; reconecta objetos.", "Archivos .txt; mensaje de éxito o de error de lectura."],
]
T(["Función", "Entradas", "Proceso", "Salidas"], ipo, anchos=[1.0, 1.35, 2.75, 1.4], titulo="Tabla IPO (Input – Process – Output)", tam=8.5)

H2("3.3 Procesamiento de datos: algoritmos y lógica")
P("**A1. Almacenamiento en arreglos que crecen.** Cada colección es un arreglo de objetos con un contador de elementos "
  "usados. Si el arreglo se llena, se crea uno del doble de tamaño y se copian los elementos (Arrays.copyOf): el costo "
  "amortizado de insertar es O(1).")
P("**A2. Búsqueda.** Búsqueda lineal por número (O(n)); suficiente para el tamaño esperado y fácil de seguir.")
P("**A3. Detección de solapamiento de fechas.** Dos estadías [e1, s1) y [e2, s2) se solapan si y solo si "
  "e2 < s1 y s2 > e1. El día de salida no cuenta, por lo que otro huésped puede entrar ese día.", espacio=2)
CODE("""función estaDisponibleEn(habitación h, entrada, salida):
    para cada reservación r del hotel:
        si r.habitación == h y r.estaVigente() y r.seSolapaCon(entrada, salida):
            devolver falso
    devolver verdadero

Reservacion.seSolapaCon(e, s):  devolver  e < fechaSalida  Y  s > fechaEntrada""")
P("**A4. Cálculo del costo total.** Se recorre la estadía noche por noche (porque el precio depende de la temporada de "
  "cada noche), se resta el descuento que decide el tipo de habitación (polimorfismo), se suman los servicios y se aplica el impuesto:", espacio=2)
CODE("""subtotalHab = 0
para noche desde entrada hasta salida-1:
    subtotalHab += precioHabitación × (1.20 si mes ∈ {ene, jun, jul, dic} si no 1.00)
descuento  = subtotalHab × habitación.getDescuentoEstadia(noches)   // Estándar 0 · Deluxe 5% ≥5 · Suite 10% ≥7
servicios  = Σ precio de cada servicio extra
subtotal   = subtotalHab − descuento + servicios
total      = subtotal + subtotal × 0.115""")
P("**Ejemplo resuelto (corresponde a la captura de la sección 5).** Habitación Deluxe 201, del 30 de noviembre al 4 de "
  "diciembre (4 noches), con desayuno y spa:", espacio=2)
T(["Concepto", "Cálculo", "Monto"], [
    ["Noche del 30 nov. (temporada baja)", "$140.00 × 1.00", "$140.00"],
    ["Noches del 1, 2 y 3 dic. (temporada alta)", "3 × ($140.00 × 1.20)", "$504.00"],
    ["Descuento por estadía larga", "4 noches < 5 → 0 %", "$0.00"],
    ["Servicios extra", "Desayuno $15 + Spa $60", "$75.00"],
    ["Subtotal", "", "$719.00"],
    ["IVU 11.5 %", "$719.00 × 0.115", "$82.69"],
    ["**Total**", "", "**$801.69**"],
], anchos=[3.0, 2.3, 1.2], titulo="Ejemplo numérico del cálculo del costo")
P("**A5. Validación de datos.** Expresiones regulares para nombre (letras, espacios, punto, guion), teléfono (7 a 15 "
  "dígitos) y correo (usuario@dominio.ext); rangos para precios y números; y reglas de fechas. Los errores se reportan con "
  "DatosInvalidosException.")
P("**A6. Serialización a texto.** Cada objeto se convierte en una línea con campos separados por «|» (guardar) y se "
  "reconstruye separando la línea (cargar). Los objetos relacionados se guardan por su número y se reconectan al cargar.")

# ============================================================ 4. DESARROLLO DEL CÓDIGO
H1("4. Desarrollo del código")
H2("4.1 Codificación y buenas prácticas")
B([
    "**Un paquete por responsabilidad** (modelo, excepciones, persistencia, servicio, principal) y una clase por archivo.",
    "**Nombres claros en español** siguiendo las convenciones de Java: clases en UpperCamelCase, métodos y variables en lowerCamelCase, constantes en MAYÚSCULAS.",
    "**Encapsulación estricta:** todos los atributos son private; los datos se validan en los setters y los constructores los reutilizan.",
    "**Excepciones en lugar de códigos de error:** el modelo y el servicio lanzan excepciones específicas; solo la clase Menu las atrapa y las convierte en mensajes.",
    "**Separación de la interfaz y la lógica:** Hotel no imprime nada (excepto los reportes que devuelve como texto); todo el diálogo con el usuario está en Menu.",
    "**Recursos cerrados automáticamente:** try-with-resources en todos los BufferedReader/BufferedWriter y en el Scanner.",
    "**Sin código repetido:** métodos auxiliares (leerEntero, leerFecha, imprimirDetallesComunes…) y una sola fuente para los precios y descuentos.",
    "**Enumeraciones** para los estados, los servicios y las temporadas, en lugar de cadenas o números «mágicos».",
    "**Inyección de la fecha actual:** Hotel.hoy() es un método protegido que las pruebas sustituyen, para que los resultados no dependan del día en que se ejecutan.",
])
H2("4.2 Clases del programa")
clases = [
    ("modelo", "Cliente", "Datos y validación de un huésped.", "src/modelo/Cliente.java"),
    ("modelo", "Habitacion (abstracta)", "Atributos y comportamiento comunes de las habitaciones; implementa Facturable.", "src/modelo/Habitacion.java"),
    ("modelo", "HabitacionEstandar", "Una cama y aire acondicionado.", "src/modelo/HabitacionEstandar.java"),
    ("modelo", "HabitacionDeluxe", "Dos camas, balcón y aire; 5 % de descuento desde 5 noches.", "src/modelo/HabitacionDeluxe.java"),
    ("modelo", "Suite", "Sala, cocina y balcón; 10 % de descuento desde 7 noches.", "src/modelo/Suite.java"),
    ("modelo", "Reservacion", "Une cliente + habitación + fechas; calcula costos y genera la factura.", "src/modelo/Reservacion.java"),
    ("modelo", "Facturable (interfaz)", "Contrato calcularCosto().", "src/modelo/Facturable.java"),
    ("modelo", "EstadoHabitacion, EstadoReservacion, ServicioExtra, Temporada", "Enumeraciones.", "src/modelo/Temporada.java"),
    ("excepciones", "6 excepciones", "Errores de negocio y de validación.", "src/excepciones/OperacionInvalidaException.java"),
    ("persistencia", "ArchivoManager", "Lectura y escritura de los archivos .txt y de las facturas.", "src/persistencia/ArchivoManager.java"),
    ("servicio", "Hotel", "Lógica de negocio: clientes, habitaciones, reservaciones, check-in/out, reportes.", "src/servicio/Hotel.java"),
    ("principal", "Menu", "Interfaz de consola.", "src/principal/Menu.java"),
    ("principal", "Main", "Punto de entrada.", "src/principal/Main.java"),
]
filas = [[p, c, d, str(loc(f))] for p, c, d, f in clases]
T(["Paquete", "Clase", "Responsabilidad", "Líneas"], filas, anchos=[1.0, 1.9, 3.0, 0.6], titulo=f"Clases del programa ({LOC_SRC:,} líneas de código fuente en total)")

H2("4.3 Capturas del código fuente")
P("Las siguientes capturas muestran el código real, con sus números de línea, y explican qué concepto de POO ilustra cada fragmento.")
cods = [
    ("codigo_facturable", "Interfaz Facturable (src/modelo/Facturable.java).", "La interfaz define un único contrato: calcularCosto(). Cualquier objeto «cobrable» la implementa."),
    ("codigo_habitacion_a", "Clase abstracta Habitacion: atributos privados y constructor protegido.", "Clase abstracta que implementa Facturable. Los tres atributos son privados; el constructor protegido valida los datos mediante los setters."),
    ("codigo_habitacion_b", "Habitacion: métodos abstractos y descuento por defecto.", "Los métodos abstractos obligan a cada subclase a definir su tipo, comodidades, capacidad y cómo mostrar sus detalles. getDescuentoEstadia() devuelve 0 y las subclases lo sobrescriben."),
    ("codigo_habitacion_c", "Habitacion: implementación de Facturable y sobrecarga de calcularCostoEstadia.", "calcularCosto() cumple el contrato de la interfaz. calcularCostoEstadia existe con 1 y con 2 parámetros (sobrecarga de métodos)."),
    ("codigo_suite", "Subclase Suite (herencia, sobrecarga de constructores y polimorfismo).", "Suite extends Habitacion: dos constructores, implementa los métodos abstractos y sobrescribe getDescuentoEstadia (10 % desde 7 noches) y mostrarDetalles."),
    ("codigo_deluxe", "Subclase HabitacionDeluxe.", "Misma estructura con comodidades, capacidad y descuento propios (5 % desde 5 noches)."),
    ("codigo_cliente_constructores", "Cliente: atributos privados y tres constructores.", "Constructor vacío, constructor (id, nombre) y constructor completo: sobrecarga de constructores."),
    ("codigo_cliente_validacion", "Cliente: setter con validación.", "El setter rechaza nombres cortos o con símbolos lanzando DatosInvalidosException; así ningún objeto Cliente puede quedar con datos inválidos."),
    ("codigo_reservacion_composicion", "Reservacion: composición.", "La reservación contiene un Cliente, una Habitacion y una lista de servicios; implementa Facturable."),
    ("codigo_reservacion_costos", "Reservacion: cálculo del costo por noche, con temporada y descuento.", "Se recorre cada noche aplicando el factor de temporada; el descuento lo decide la habitación (polimorfismo)."),
    ("codigo_excepcion", "Excepción personalizada HabitacionNoDisponibleException.", "Excepción comprobada (extends Exception) lanzada cuando se intenta reservar o ocupar una habitación no libre."),
    ("codigo_excepcion2", "Excepción personalizada DatosInvalidosException.", "Excepción no comprobada (extends RuntimeException) usada por los setters para la validación básica de datos."),
    ("codigo_archivo_guardar", "ArchivoManager: guardar con BufferedWriter y FileWriter.", "try-with-resources garantiza el cierre del archivo; un registro por línea."),
    ("codigo_archivo_cargar", "ArchivoManager: cargar con BufferedReader y FileReader.", "Lee línea por línea, separa los campos y reporta la línea exacta si hay un error de formato."),
    ("codigo_hotel_arreglos", "Hotel: arreglos de objetos.", "Tres arreglos (Cliente[], Habitacion[], Reservacion[]) con sus contadores; se agrandan con Arrays.copyOf."),
    ("codigo_hotel_reservar", "Hotel.crearReservacion: validaciones y excepciones.", "Busca cliente y habitación (pueden lanzar excepciones), valida la fecha, comprueba la disponibilidad y guarda la reservación."),
    ("codigo_hotel_checkin", "Hotel.checkIn.", "La habitación pasa a OCUPADA, el cliente a hospedado y la reservación a ACTIVA; cada precondición tiene su excepción."),
    ("codigo_hotel_checkout", "Hotel.checkOut.", "La habitación vuelve a DISPONIBLE, se calcula y congela el costo total y se guarda la factura."),
    ("codigo_menu", "Menu: ciclo principal.", "Ciclo con las 8 opciones; cada opción delega en un método. Si se acaba la entrada, el programa termina sin error."),
    ("codigo_main", "Main: punto de entrada.", "Carga los datos (o crea el inventario inicial) y arranca el menú."),
]
for nombre, ley, expl in cods:
    ruta = os.path.join(CAPT, nombre + ".png")
    IMG(ruta, ley, ancho=6.4, alto_max=5.6)
    P(expl, tam=10)

H2("4.4 Comentarios y documentación del código")
B([
    "**Javadoc** en todas las clases y en los métodos públicos principales: describe el propósito, los parámetros (@param), lo que devuelve (@return) y las excepciones (@throws).",
    "**Comentarios de bloque** que explican decisiones de diseño (por ejemplo, por qué el día de salida queda libre o por qué se valida antes de modificar un cliente).",
    "**Comentarios de línea** solo donde el código no se explica solo.",
    "**Documentación HTML generada:** carpeta docs/javadoc (abrir docs/javadoc/index.html). En IntelliJ: Tools → Generate JavaDoc.",
])
CODE("""/**
 * Verifica si el rango [entrada, salida) choca con esta reservación.
 * El día de salida queda libre para que otro huésped entre ese mismo día.
 */
public boolean seSolapaCon(LocalDate entrada, LocalDate salida) {
    return entrada.isBefore(fechaSalida) && salida.isAfter(fechaEntrada);
}""")

# ============================================================ 5. PRUEBAS
H1("5. Pruebas")
H2("5.1 Estrategia de pruebas")
cu = sum(len(CLASES_T[c]) for c in ("ClienteTest", "HabitacionTest", "ReservacionTest", "ArchivoManagerTest"))
ci = len(CLASES_T["HotelTest"])
cs = len(CLASES_T["SistemaTest"])
T(["Nivel", "Qué verifica", "Clases de prueba", "Pruebas", "Cómo"], [
    ["**Unidad**", "Cada clase por separado: validaciones, constructores, herencia, polimorfismo, interfaz, costos, lectura/escritura de archivos.", "ClienteTest, HabitacionTest, ReservacionTest, ArchivoManagerTest", str(cu), "JUnit 5"],
    ["**Integración**", "Que Hotel, modelo, excepciones y persistencia funcionen juntos: flujos completos, bordes de fechas, guardar y volver a cargar.", "HotelTest", str(ci), "JUnit 5 (carpeta temporal, fecha fija)"],
    ["**Sistema**", "El programa completo como lo usa una persona: se escriben las opciones del menú y se comprueba lo que se imprime y los archivos que se crean.", "SistemaTest", str(cs), "JUnit 5 + entrada simulada"],
    ["**Sistema (manual)**", "Recorrido de todo el menú con datos reales y verificación visual de los resultados.", "Ejecuciones de la sección 6 (manual de usuario)", "24 casos", "Ejecución real (--eco)"],
], anchos=[0.9, 2.6, 1.5, 0.6, 0.9], titulo=f"Niveles de prueba ({TOTAL_OK} pruebas automatizadas)", tam=9)

H2("5.2 Pruebas de unidad")
P("Cada prueba comprueba un comportamiento concreto. Ejemplos representativos:", espacio=2)
B([
    "**Cliente:** un nombre vacío, con números, un teléfono corto o un correo sin @ lanzan DatosInvalidosException; los tres constructores dejan los valores esperados.",
    "**Habitación:** el mismo arreglo guarda los tres tipos y cada uno responde distinto (polimorfismo); mostrarDetalles() imprime las comodidades de su tipo; los descuentos de 0 %, 5 % y 10 % se aplican según el tipo; precio ≤ 0 o descuento fuera de rango se rechazan.",
    "**Reservación:** salida anterior a la entrada es inválida; el costo en temporada baja, alta y en una estadía que cruza de una a otra; descuento más servicios; el día de salida queda libre (solapamiento).",
    "**ArchivoManager:** los tres archivos se escriben y se leen con los mismos datos; una línea corrupta produce una IOException que indica el número de línea; las reservaciones se reconectan con los mismos objetos Cliente y Habitacion.",
])
IMG(os.path.join(CAPT, "codigo_test_polimorfismo.png"), "Prueba de unidad: polimorfismo en HabitacionTest.", ancho=6.2, alto_max=3.5)
H2("5.3 Pruebas de integración")
P("HotelTest usa una carpeta temporal (@TempDir) y fija la fecha «de hoy» para que sean repetibles. Cubre, entre otros:", espacio=2)
B([
    "Flujo completo reservar → check-in → check-out, verificando estados de la habitación y del cliente, el costo ($500 × 1.115) y que se cree la factura en disco.",
    "Doble reserva rechazada con HabitacionNoDisponibleException; el día de salida permite que entre otro huésped.",
    "Cancelar libera la habitación; no se puede cancelar dos veces; no se puede reservar en el pasado.",
    "Check-in antes de la fecha, check-in doble y check-out sin check-in rechazados con OperacionInvalidaException.",
    "Un cliente con dos estadías activas sigue «hospedado» hasta cerrar la última.",
    "Guardar y cargar: los datos, los estados y los contadores se conservan; los números nuevos no se repiten.",
    "El arreglo de clientes crece automáticamente al pasar de su capacidad inicial (26 clientes).",
])
IMG(os.path.join(CAPT, "codigo_test_integracion.png"), "Prueba de integración: flujo completo en HotelTest.", ancho=6.2, alto_max=5.0)
H2("5.4 Pruebas de sistema")
P("SistemaTest ejecuta Menu con un Scanner alimentado por texto (como si se escribiera en el teclado) y comprueba la "
  "salida: el menú con las 8 opciones, el rechazo de opciones y datos inválidos, el escenario completo de un huésped "
  "(cliente → habitación → reservación → check-in → check-out → factura → guardar) y la persistencia entre dos ejecuciones.", espacio=2)
IMG(os.path.join(CAPT, "codigo_test_sistema.png"), "Prueba de sistema: escenario completo de un huésped en SistemaTest.", ancho=6.2, alto_max=5.0)
P("Además se hizo un **recorrido manual completo** del programa. Los 24 casos de la tabla siguiente se ejecutaron con el "
  "programa real; la evidencia (capturas de la salida) está en el manual de usuario, sección indicada en la última columna.", espacio=4)
cp = [
    ["CP-01", "Registrar cliente válido", "María Rivera Soto · 787-555-1234 · maria@correo.com", "Cliente #1 registrado", "✔ Correcto", "B.4"],
    ["CP-02", "Teléfono inválido", "Teléfono «12»", "✘ El teléfono debe tener entre 7 y 15 dígitos", "✔ Correcto", "B.4"],
    ["CP-03", "Consultar cliente inexistente", "Cliente 99", "✘ No existe un cliente con el número 99", "✔ Correcto", "B.4"],
    ["CP-04", "Buscar por nombre", "Texto «vega»", "Muestra a Carlos Vega", "✔ Correcto", "B.4"],
    ["CP-05", "Modificar cliente", "Cliente 2 → «Carlos A. Vega»", "Cliente actualizado", "✔ Correcto", "B.4"],
    ["CP-06", "Eliminar cliente sin reservaciones", "Cliente 3 + confirmación «s»", "Cliente eliminado", "✔ Correcto", "B.4"],
    ["CP-07", "Habitación duplicada", "Deluxe 201", "✘ Ya existe la habitación 201", "✔ Correcto", "B.5"],
    ["CP-08", "Tipo de habitación desconocido", "«presidencial»", "✘ Tipo de habitación desconocido", "✔ Correcto", "B.5"],
    ["CP-09", "Habitación inexistente", "Habitación 999", "✘ No existe la habitación 999", "✔ Correcto", "B.5"],
    ["CP-10", "Detalles polimórficos", "Habitaciones 301, 201 y 101", "Cada tipo muestra sus comodidades y promoción", "✔ Correcto", "B.5"],
    ["CP-11", "Crear reservación con servicios", "Cliente 1 · hab. 201 · 4 noches · desayuno + spa", "Reservación #1000 · costo estimado $801.69", "✔ Correcto", "B.6"],
    ["CP-12", "Reserva que se solapa", "Hab. 201 del 2 al 5 dic.", "✘ La habitación 201 ya está reservada entre 2026-12-02 y 2026-12-05", "✔ Correcto", "B.6"],
    ["CP-13", "Suite con descuento", "Hab. 301 · 8 noches (dic.) + transporte", "Costo estimado $2436.28 (descuento 10 %)", "✔ Correcto", "B.6"],
    ["CP-14", "Cancelar y volver a cancelar", "Reservación 1002 (dos veces)", "✔ cancelada; luego ✘ solo se cancelan las confirmadas", "✔ Correcto", "B.6"],
    ["CP-15", "Fecha en el pasado", "Entrada 2020-01-01", "✘ La fecha de entrada no puede estar en el pasado", "✔ Correcto", "B.6"],
    ["CP-16", "Agregar servicio extra", "Reservación 1000 + lavandería", "Nuevo costo estimado $812.84", "✔ Correcto", "B.6"],
    ["CP-17", "Check-in", "Reservación 1000", "Habitación 201 «Ocupada»; cliente hospedado", "✔ Correcto", "B.7"],
    ["CP-18", "Check-in repetido", "Reservación 1000", "✘ La reservación está Activa", "✔ Correcto", "B.7"],
    ["CP-19", "Check-in antes de la fecha", "Reservación 1001 (entra el 1 dic.)", "✘ Aún no es la fecha de entrada (2026-12-01)", "✔ Correcto", "B.7"],
    ["CP-20", "Check-out sin check-in", "Reservación 1001", "✘ Primero debe hacer check-in", "✔ Correcto", "B.7"],
    ["CP-21", "Ocupación actual", "Reportes → 5", "1 de 9 habitaciones (11.1 %)", "✔ Correcto", "B.7"],
    ["CP-22", "Check-out y factura", "Reservación 1000", "Habitación «Disponible»; factura con TOTAL $812.84; archivo creado", "✔ Correcto", "B.7"],
    ["CP-23", "Opción inválida y texto no numérico", "«99» y «abc»", "«Opción inválida» y «Debe escribir un número entero»", "✔ Correcto", "B.10"],
    ["CP-24", "Persistencia entre ejecuciones", "Cerrar y volver a abrir", "«Datos cargados desde datos/» con todos los datos", "✔ Correcto", "B.9"],
]
T(["ID", "Prueba", "Entrada", "Resultado esperado y obtenido", "Estado", "Evidencia"], cp,
  anchos=[0.5, 1.35, 1.6, 2.1, 0.55, 0.5], titulo="Casos de prueba de sistema ejecutados manualmente", tam=8)
H2("5.5 Resultados de la ejecución de las pruebas automatizadas")
P(f"Resultado de ejecutar `./probar.sh` (o «Todas las pruebas» en IntelliJ): **{TOTAL_OK} pruebas encontradas, {TOTAL_OK} exitosas, 0 fallidas**.".replace("`", ""))
CAP("10_pruebas_junit", "Resultado de las pruebas JUnit: todas exitosas.", ancho=5.6)

# ============================================================ 6. DOCUMENTACIÓN
H1("6. Documentación del programa")
P("Esta sección contiene los dos manuales que pide el enunciado: **A. Manual técnico** (para quien mantiene o amplía el "
  "programa) y **B. Manual de usuario** (para quien lo usa en la recepción del hotel).")
H2("A. Manual técnico")
H3("A.1 Visión general y arquitectura")
P("La aplicación está organizada en capas con dependencia en un solo sentido: **principal** (consola) → **servicio** (reglas de "
  "negocio) → **modelo** y **persistencia**. El paquete **excepciones** lo usan todas las capas. Esto permite, por ejemplo, "
  "reemplazar la consola por una interfaz gráfica sin tocar la lógica.")
H3("A.2 Clases principales")
def cl(nombre, que, attrs, mets):
    P(f"**{nombre}** — {que}", espacio=1)
    P("Atributos: " + attrs, tam=10, espacio=1)
    P("Métodos clave: " + mets, tam=10, espacio=6)
cl("Habitacion (abstracta)", "base de la jerarquía.", "numero, precio, estado (todos private).",
   "mostrarDetalles(), getTipo(), getCaracteristicas(), getCapacidad() (abstractos); getDescuentoEstadia(int); calcularCosto(); calcularCostoEstadia(int) y (int, double).")
cl("HabitacionEstandar / HabitacionDeluxe / Suite", "subclases concretas.", "heredan los de Habitacion; constantes PRECIO_BASE.",
   "constructores (numero) y (numero, precio); implementan los métodos abstractos; Deluxe y Suite sobrescriben getDescuentoEstadia.")
cl("Cliente", "huésped del hotel.", "id, nombre, telefono, email, hospedado.",
   "constructores sobrecargados; setters con validación; toString().")
cl("Reservacion", "estadía de un cliente en una habitación.", "numero, cliente, habitacion, fechaEntrada, fechaSalida, estado, servicios, costoFinal.",
   "seSolapaCon(), estaVigente(), getNoches(), calcularSubtotalHabitacion(), calcularDescuento(), calcularServicios(), calcularImpuesto(), calcularCosto(), generarFactura().")
cl("Hotel", "reglas de negocio y almacenamiento en arreglos.", "Cliente[], Habitacion[], Reservacion[] con sus contadores, siguienteIdCliente, siguienteNumeroReservacion, ArchivoManager.",
   "registrar/modificar/buscar/eliminarCliente; registrarHabitacion; habitacionesDisponibles; crearReservacion; cancelarReservacion; checkIn; checkOut; reporte*(); guardar(); cargar().")
cl("ArchivoManager", "lectura y escritura de texto.", "carpeta (File).",
   "guardar/cargar Clientes, Habitaciones y Reservaciones; guardarFactura(); existenDatos().")
cl("Menu / Main", "interfaz de consola y arranque.", "hotel, Scanner, eco.",
   "iniciar(); un método por opción del menú; leerEntero(), leerDecimal(), leerFecha().")
H3("A.3 Relaciones entre clases")
T(["Relación", "Clases", "Tipo UML"], [
    ["Habitacion ← HabitacionEstandar, HabitacionDeluxe, Suite", "Herencia (generalización)", "Triángulo hueco"],
    ["Facturable ← Habitacion, Reservacion", "Realización de interfaz", "Línea punteada con triángulo hueco"],
    ["Reservacion ◆→ Cliente, Habitacion", "Composición", "Rombo relleno"],
    ["Reservacion → ServicioExtra, EstadoReservacion, Temporada", "Asociación / dependencia", "Flecha"],
    ["Hotel → Cliente[], Habitacion[], Reservacion[]", "Agregación en arreglos", "Flecha"],
    ["Hotel → ArchivoManager", "Dependencia (usa)", "Flecha punteada"],
    ["Menu → Hotel; Main → Menu, Hotel", "Dependencia (usa)", "Flecha"],
    ["Hotel, Menu, modelo ⇢ excepciones", "Lanzan / atrapan", "Flecha punteada"],
], anchos=[3.3, 1.9, 1.3], titulo="Relaciones entre clases")
H3("A.4 Aplicación de los conceptos de POO (con ubicación en el código)")
ub = [
    ["Encapsulación", "Cliente.java", linea("src/modelo/Cliente.java", "private int id;"), "Atributos privados + setters que validan"],
    ["Sobrecarga de constructores", "Cliente.java", linea("src/modelo/Cliente.java", "public Cliente()"), "Tres constructores"],
    ["Clase abstracta", "Habitacion.java", linea("src/modelo/Habitacion.java", "public abstract class"), "abstract class + 4 métodos abstractos"],
    ["Interfaz", "Facturable.java", linea("src/modelo/Facturable.java", "public interface"), "calcularCosto()"],
    ["Herencia", "Suite.java", linea("src/modelo/Suite.java", "public class Suite"), "extends Habitacion"],
    ["Polimorfismo (sobrescritura)", "Suite.java", linea("src/modelo/Suite.java", "getDescuentoEstadia"), "Cada tipo define su descuento"],
    ["Sobrecarga de métodos", "Habitacion.java", linea("src/modelo/Habitacion.java", "public double calcularCostoEstadia(int noches)"), "calcularCostoEstadia(int) / (int, double)"],
    ["Composición", "Reservacion.java", linea("src/modelo/Reservacion.java", "private Cliente cliente;"), "Cliente y Habitacion dentro de Reservacion"],
    ["Arreglos de objetos", "Hotel.java", linea("src/servicio/Hotel.java", "private Cliente[] clientes"), "Cliente[], Habitacion[], Reservacion[]"],
    ["Excepciones personalizadas", "Hotel.java", linea("src/servicio/Hotel.java", "throw new HabitacionNoDisponibleException"), "Doble reserva"],
    ["Persistencia con BufferedWriter", "ArchivoManager.java", linea("src/persistencia/ArchivoManager.java", "public void guardarClientes"), "Guardar clientes"],
    ["Persistencia con BufferedReader", "ArchivoManager.java", linea("src/persistencia/ArchivoManager.java", "public Cliente[] cargarClientes"), "Cargar clientes"],
]
T(["Concepto", "Archivo", "Línea", "Qué se ve"], [[a, b, str(c), d] for a, b, c, d in ub],
  anchos=[1.8, 1.5, 0.55, 2.65], titulo="Ubicación de cada concepto de POO")
H3("A.5 Manejo de excepciones")
T(["Excepción", "Tipo", "Se lanza cuando…", "Dónde se atrapa"], [
    ["ClienteNoEncontradoException", "Comprobada", "El número de cliente no existe.", "Menu (clientes, reservaciones)"],
    ["HabitacionNoDisponibleException", "Comprobada", "La habitación se solapa con otra reservación o sigue ocupada al hacer check-in.", "Menu (reservar, check-in)"],
    ["HabitacionNoEncontradaException", "Comprobada", "El número de habitación no existe.", "Menu"],
    ["ReservacionNoEncontradaException", "Comprobada", "El número de reservación no existe.", "Menu"],
    ["OperacionInvalidaException", "Comprobada", "La operación no corresponde al estado actual (check-out sin check-in, cancelar una activa, fecha pasada, habitación repetida…).", "Menu"],
    ["DatosInvalidosException", "No comprobada", "Un setter o constructor recibe un dato inválido (nombre, teléfono, correo, precio, fechas…).", "Menu y pruebas"],
], anchos=[2.0, 0.9, 2.5, 1.1], titulo="Excepciones personalizadas (el enunciado exige al menos 2)", tam=9)
H3("A.6 Dependencias y configuración")
B([
    "**Para ejecutar:** solo el JDK 11 o superior; no hay librerías externas.",
    "**Para probar:** lib/junit-console.jar (JUnit 5), ya incluido en el proyecto.",
    "**Carpeta de datos:** por defecto datos/ junto al lugar desde donde se ejecuta el programa; se puede indicar otra como primer argumento.",
    "**Codificación:** UTF-8; la configuración de ejecución de IntelliJ ya incluye -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8.",
    "**Argumento --eco:** repite en pantalla cada línea leída; sirve para ejecutar el programa con un archivo de entradas (java -jar hotel.jar --eco < entradas.txt).",
])
H3("A.7 Cómo ampliar el sistema")
N([
    "Para un nuevo tipo de habitación (p. ej. «Presidencial»): crear una clase que extienda Habitacion e implemente los 4 métodos abstractos.",
    "Añadirla en el switch de Hotel.registrarHabitacion y en el de ArchivoManager.cargarHabitaciones.",
    "Para un nuevo servicio extra o una nueva temporada: añadir un valor a la enumeración ServicioExtra o cambiar Temporada.de().",
    "Para una interfaz gráfica: crear una clase nueva en principal que use Hotel igual que Menu.",
])
H3("A.8 Limitaciones conocidas")
B([
    "Las búsquedas son lineales (O(n)); para miles de registros convendría una base de datos o mapas.",
    "Los archivos de texto no soportan acceso simultáneo de varios usuarios.",
    "No hay usuarios ni contraseñas, ni pasarela de pago.",
    "El número de habitaciones y los precios iniciales están en el código (Hotel.cargarHabitacionesPorDefecto), aunque se pueden agregar otras desde el menú.",
])

# ---------------------------------------------------------------- Manual de usuario
H2("B. Manual de usuario")
H3("B.1 ¿Para qué sirve el programa?")
P("Le permite al personal de recepción registrar huéspedes, reservar habitaciones sin que se crucen las fechas, hacer el "
  "check-in y el check-out, y obtener la factura y los reportes. Todo se maneja escribiendo el número de una opción y "
  "presionando Enter.")
P("**Cómo leer las capturas:** «✔» indica que la operación salió bien y «✘» que hubo un error explicado en el mensaje; "
  "el texto en amarillo es lo que escribió el usuario; una línea «[···]» indica que se volvió a mostrar un menú idéntico al anterior "
  "(se omite en la imagen para ahorrar espacio, pero el programa sí lo muestra).")
H3("B.2 Cómo iniciar el programa")
P("**Opción 1 — Desde IntelliJ IDEA (recomendada):**", espacio=2)
N([
    "Abra IntelliJ IDEA y elija File → Open. Seleccione la carpeta «hotel» (la que contiene hotel.iml) y presione OK.",
    "Si IntelliJ pide un JDK, elija File → Project Structure → Project → SDK y seleccione un JDK 11 o superior.",
    "Arriba a la derecha, en la lista de configuraciones, elija «Main» y presione el botón verde Run (o Shift+F10).",
    "El programa aparece en la ventana Run (abajo). Haga clic dentro de esa ventana y escriba las opciones.",
])
P("**Opción 2 — Desde la consola:**", espacio=2)
CODE("cd hotel\n./compilar.sh        # en Windows:  compilar.bat\n./ejecutar.sh        # en Windows:  ejecutar.bat")
CAP("09_compilacion", "Compilación del proyecto y generación de hotel.jar.", ancho=5.6)
H3("B.3 Menú principal")
P("Al abrir el programa se muestra el menú principal. Escriba el número de la opción y presione Enter. La primera vez, "
  "como no hay datos guardados, se crea el inventario inicial de 8 habitaciones (3 Estándar, 3 Deluxe y 2 Suite).")
CAP("01_menu_principal", "Menú principal del sistema.", ancho=4.6)
H3("B.4 Opción 1: Gestionar clientes")
P("Submenú: 1 Registrar · 2 Modificar · 3 Consultar por número · 4 Buscar por nombre · 5 Eliminar · 0 Volver.", espacio=2)
B([
    "**Registrar:** escriba nombre completo, teléfono y correo. El número de cliente se asigna solo. Si un dato no es válido, el programa lo explica y no registra al cliente.",
    "**Modificar:** escriba el número del cliente y los datos nuevos. Si alguno es inválido no se cambia nada.",
    "**Consultar / Buscar:** por número exacto, o por una parte del nombre (sin importar mayúsculas).",
    "**Eliminar:** pide confirmación. No se puede eliminar a un cliente con reservaciones vigentes.",
])
CAP("02_clientes", "Gestión de clientes: registrar, error de validación, consultar, buscar, modificar y eliminar.", ancho=5.6)
H3("B.5 Opción 2: Gestionar habitaciones")
P("Submenú: 1 Registrar · 2 Ver detalles · 3 Listar · 4 Consultar disponibilidad por fechas · 0 Volver.", espacio=2)
B([
    "**Registrar:** tipo (estandar, deluxe o suite), número y precio por noche. Escriba 0 para usar el precio base del tipo.",
    "**Ver detalles:** muestra precio, estado, capacidad, comodidades y la promoción del tipo de habitación.",
    "**Disponibilidad:** escriba la fecha de entrada y de salida (aaaa-mm-dd, por ejemplo 2026-12-20, o d/m/aaaa, por ejemplo 20/12/2026).",
])
CAP("03_habitaciones", "Gestión de habitaciones: listado, detalles por tipo, registro y errores.", ancho=5.6)
H3("B.6 Opción 3: Crear reservación (y administrar reservaciones)")
P("Submenú: 1 Crear · 2 Cancelar · 3 Consultar · 4 Mostrar disponibilidad · 5 Agregar servicio extra · 0 Volver.", espacio=2)
N([
    "Elija 1 (Crear) y escriba el número del cliente.",
    "Escriba las fechas de entrada y de salida. El programa muestra solo las habitaciones libres en esas fechas.",
    "Escriba el número de la habitación y, si lo desea, los servicios extra separados por coma (por ejemplo 1,2).",
    "El programa muestra la reservación y el costo estimado, que incluye el impuesto.",
])
CAP("04_reservaciones", "Reservaciones: disponibilidad, creación con servicios, rechazo por solapamiento, descuento de Suite, cancelación y consulta.", ancho=5.6)
H3("B.7 Opciones 4 y 5: Check-in y Check-out")
B([
    "**Check-in (4):** escriba el número de la reservación. Solo se puede desde la fecha de entrada y si la reservación está confirmada. La habitación pasa a «Ocupada».",
    "**Check-out (5):** escriba el número de la reservación activa. La habitación vuelve a «Disponible», se muestra la factura y se guarda en datos/facturas/.",
])
CAP("05_checkin_checkout", "Check-in, errores de check-in/check-out, ocupación actual y factura del check-out.", ancho=5.6)
H3("B.8 Opción 6: Reportes")
P("Submenú: 1 Habitaciones · 2 Clientes · 3 Reservaciones · 4 Ingresos · 5 Ocupación actual · 0 Volver.", espacio=2)
CAP("06_reportes", "Reportes del sistema.", ancho=5.6)
H3("B.9 Opciones 7 y 8: Guardar información y salir")
P("La opción 7 guarda todo en la carpeta datos/. Al salir (opción 8) el programa pregunta si desea guardar. La próxima vez que "
  "abra el programa verá «Datos cargados desde datos/» y encontrará todo como lo dejó. Los archivos son de texto y se pueden abrir con el Bloc de notas.")
CAP("08_archivos_txt", "Archivos generados por el programa (clientes, habitaciones, reservaciones y factura).", ancho=5.8)
H3("B.10 Mensajes de error frecuentes")
CAP("07_errores", "El programa no se cierra ante opciones inválidas o texto en lugar de números.", ancho=5.0)
T(["Mensaje", "Qué significa", "Qué hacer"], [
    ["Debe escribir un número entero.", "Escribió letras donde se pedía un número.", "Escriba solo dígitos."],
    ["Fecha inválida. Use aaaa-mm-dd o d/m/aaaa.", "La fecha está mal escrita.", "Ejemplo: 2026-12-20 o 20/12/2026."],
    ["El teléfono debe tener entre 7 y 15 dígitos.", "El teléfono es muy corto o muy largo.", "Corrija el número."],
    ["No existe un cliente con el número N.", "Ese cliente no está registrado.", "Consulte el reporte de clientes o regístrelo."],
    ["La habitación N ya está reservada entre …", "Otra reservación ocupa esas fechas.", "Elija otra habitación o cambie las fechas."],
    ["La fecha de entrada no puede estar en el pasado.", "Intentó reservar para un día que ya pasó.", "Use hoy o una fecha futura."],
    ["Aún no es la fecha de entrada (…).", "Intentó el check-in antes de tiempo.", "Hágalo desde la fecha de entrada."],
    ["… primero debe hacer check-in.", "Intentó el check-out de una reservación sin check-in.", "Haga el check-in primero."],
], anchos=[2.3, 2.2, 2.0], titulo="Mensajes de error y cómo resolverlos", tam=9)
H3("B.11 Recomendaciones")
B([
    "Guarde (opción 7) después de hacer cambios importantes; no espere al final.",
    "Haga copia de seguridad de la carpeta datos/ regularmente.",
    "No edite los archivos .txt a mano mientras el programa está abierto.",
    "Para empezar de cero, cierre el programa y borre la carpeta datos/.",
])

# ============================================================ 7. IMPLEMENTACIÓN
H1("7. Implementación y funcionalidad")
H2("7.1 Configuración del entorno de producción")
T(["Elemento", "Configuración"], [
    ["Java", "JDK 11 o superior instalado (java -version). Probado con JDK 21."],
    ["Programa", "hotel.jar (se genera con compilar.sh / compilar.bat o desde IntelliJ) o el proyecto abierto en IntelliJ IDEA."],
    ["Carpeta de datos", "Se crea sola (datos/). Debe tener permiso de escritura. Se puede cambiar: java -jar hotel.jar C:\\Hotel\\datos"],
    ["Codificación", "UTF-8: java -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -jar hotel.jar (ejecutar.sh/.bat ya lo hacen)."],
    ["Consola de Windows", "Usar chcp 65001 antes de ejecutar (ejecutar.bat ya lo hace) o ejecutar desde IntelliJ."],
    ["Respaldo", "Copiar periódicamente la carpeta datos/."],
], anchos=[1.5, 5.0], titulo="Configuración de producción")
H2("7.2 Configuración en IntelliJ IDEA paso a paso")
N([
    "**Abrir el proyecto:** File → Open → carpeta «hotel» (la que contiene hotel.iml, no la raíz del repositorio).",
    "**JDK:** File → Project Structure → Project → SDK: elegir JDK 11+ (si no aparece: Add SDK → Download JDK).",
    "**Carpetas de código:** src debe aparecer en azul (Sources Root) y test en verde (Test Sources Root). Ya vienen así en hotel.iml; si no, clic derecho en la carpeta → Mark Directory as.",
    "**Librería de pruebas:** Project Structure → Libraries debe mostrar «junit-console». Si no, + → Java → lib/junit-console.jar.",
    "**Codificación:** Settings → Editor → File Encodings → UTF-8 en los tres campos.",
    "**Ejecutar:** configuración «Main» → Run (Shift+F10). Para otra carpeta de datos: Edit Configurations → Program arguments.",
    "**Probar:** configuración «Todas las pruebas» → Run, o clic derecho en la carpeta test → Run 'All Tests'.",
    "**Javadoc:** Tools → Generate JavaDoc → Output directory docs/javadoc.",
])
H2("7.3 Compilar, empaquetar y ejecutar por consola")
CODE("""./compilar.sh      # javac + jar  →  hotel.jar
./ejecutar.sh      # java -jar hotel.jar
./probar.sh        # compila las pruebas y ejecuta JUnit
# Windows: compilar.bat y ejecutar.bat""")
H2("7.4 Lista de verificación de implementación")
T(["Verificación", "Resultado"], [
    ["El proyecto compila sin errores ni advertencias", "✔ (javac con UTF-8)"],
    [f"Las {TOTAL_OK} pruebas automatizadas pasan", "✔ 0 fallidas"],
    ["El programa arranca sin datos previos y crea el inventario", "✔ Verificado en el recorrido manual"],
    ["Guardar → cerrar → abrir recupera todos los datos", "✔ CP-24 y SistemaTest.persistenciaEntreEjecuciones"],
    ["Una entrada inválida nunca cierra el programa", "✔ CP-02, CP-03, CP-23"],
    ["Los archivos se crean en datos/ y facturas/", "✔ Sección B.9"],
    ["Acentos y ñ se ven bien", "✔ Con UTF-8"],
    ["Documentación Javadoc generada", "✔ docs/javadoc/index.html"],
], anchos=[4.6, 1.9], titulo="Lista de verificación")
H2("7.5 Solución de problemas")
T(["Problema", "Causa probable", "Solución"], [
    ["Los acentos salen como «?» o símbolos raros", "La consola no usa UTF-8.", "Usar la configuración «Main» de IntelliJ, ejecutar.sh/.bat o añadir -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8."],
    ["«Project JDK is not defined» en IntelliJ", "No hay JDK seleccionado.", "Project Structure → Project → SDK."],
    ["Las pruebas no se ejecutan en IntelliJ", "Falta la librería JUnit.", "Project Structure → Libraries → + → lib/junit-console.jar."],
    ["«No se pudieron leer los archivos de datos»", "Un .txt está dañado.", "Revise la línea que indica el mensaje, o borre la carpeta datos/ para empezar de cero."],
    ["El check-in no se permite", "La fecha de entrada aún no llega o la habitación sigue ocupada.", "Verifique la fecha y el estado de la habitación."],
], anchos=[1.9, 1.8, 2.8], titulo="Problemas frecuentes", tam=9)

# ============================================================ 8. CUMPLIMIENTO
H1("8. Cumplimiento de la rúbrica y de los requisitos del enunciado")
H2("8.1 Rúbrica del avalúo de curso")
T(["Punto de la rúbrica", "Dónde se cumple", "Estado"], [
    ["1. Definición — objetivos del programa", "Sección 1.2", "✔"],
    ["1. Definición — requisitos del usuario", "Sección 1.4 (requisitos funcionales, no funcionales y reglas de negocio)", "✔"],
    ["2. Diseño — diagrama de flujo", "Sección 2.1 (3 diagramas)", "✔"],
    ["2. Diseño — especificaciones técnicas", "Sección 2.3", "✔"],
    ["3. Análisis — recopilación de datos", "Sección 3.1", "✔"],
    ["3. Análisis — tabla IPO", "Sección 3.2", "✔"],
    ["3. Análisis — procesamiento de datos (algoritmos)", "Sección 3.3", "✔"],
    ["4. Código — codificación con buenas prácticas", "Sección 4.1–4.3 y carpeta src/", "✔"],
    ["4. Código — comentarios y documentación", "Sección 4.4 y docs/javadoc", "✔"],
    ["5. Pruebas — de unidad", "Sección 5.2 (35 pruebas)", "✔"],
    ["5. Pruebas — de integración", "Sección 5.3 (29 pruebas)", "✔"],
    ["5. Pruebas — de sistema", "Sección 5.4 (7 pruebas + 24 casos manuales)", "✔"],
    ["6. Documentación — manual técnico", "Sección 6.A", "✔"],
    ["7. Implementación — configuración", "Sección 7", "✔"],
    ["Metodología OO mediante UML", "Sección 2.2 (casos de uso, clases, paquetes y secuencia)", "✔"],
    ["Capturas de pantalla del código y de las salidas", "Secciones 4.3, 5 y 6.B", "✔"],
], anchos=[2.9, 3.0, 0.6], titulo="Cumplimiento de la rúbrica")
H2("8.2 Requisitos del enunciado del proyecto")
T(["Requisito del enunciado", "Cómo se cumple"], [
    ["Módulo 1: clientes (número, nombre, teléfono, correo; registrar, modificar, consultar, eliminar)", "Cliente, Hotel (módulo 1) y menú opción 1."],
    ["Módulo 2: habitaciones (número, tipo, precio, estado) de tipo Estándar, Deluxe y Suite con sus características", "Habitacion y subclases; menú opción 2."],
    ["Módulo 3: crear, cancelar, consultar reservación y mostrar disponibilidad; datos de la reservación", "Reservacion, Hotel; menú opción 3."],
    ["Módulo 4: check-in (Ocupada + hospedado) y check-out (Disponible + costo total)", "Hotel.checkIn y checkOut; menú opciones 4 y 5."],
    ["Módulo 5: reportes de habitaciones, clientes y reservaciones", "Hotel.reporte*; menú opción 6."],
    ["Herencia Habitacion → Estandar, Deluxe, Suite", "Paquete modelo."],
    ["Clase abstracta con mostrarDetalles()", "Habitacion."],
    ["Interfaz Facturable con calcularCosto()", "Facturable; implementada por Habitacion y Reservacion."],
    ["Polimorfismo (Habitacion h = new Suite(); h.mostrarDetalles())", "Prueba HabitacionTest.polimorfismo y menú opción 2 → Ver detalles."],
    ["Composición: Reservacion con Cliente y Habitacion", "Reservacion."],
    ["Encapsulación: atributos privados, getters/setters y validación", "Todas las clases."],
    ["Sobrecarga de constructores (Cliente con 3 constructores)", "Cliente; también habitaciones y Reservacion."],
    ["Sobrecarga de métodos", "calcularCostoEstadia, habitacionesDisponibles, crearReservacion, registrarHabitacion."],
    ["Al menos dos excepciones personalizadas", "6 excepciones (incluyen HabitacionNoDisponibleException y ClienteNoEncontradoException)."],
    ["Arreglos de objetos", "Hotel: Cliente[], Habitacion[], Reservacion[]."],
    ["Persistencia en clientes.txt, habitaciones.txt y reservaciones.txt con FileWriter, FileReader, BufferedReader y BufferedWriter", "ArchivoManager."],
    ["Menú principal con las 8 opciones", "Menu.mostrarMenuPrincipal."],
    ["Estructura sugerida (modelo, excepciones, persistencia, principal)", "Respetada; se añadió el paquete servicio."],
    ["Entregables: código fuente, diagrama UML, manual técnico y manual de usuario con capturas", "Carpeta src/, secciones 2.2, 6.A y 6.B."],
], anchos=[3.6, 2.9], titulo="Requisitos del enunciado y su cumplimiento")
H2("8.3 Extensiones propias (más allá del enunciado)")
B([
    "Servicios extra por reservación, tarifa por temporada, descuentos por estadía larga e impuesto IVU, con factura en pantalla y en archivo.",
    "Reportes de ingresos y de ocupación; búsqueda de clientes por nombre; consulta de disponibilidad por fechas y tipo.",
    "Validación de choques de fechas, fechas pasadas, estados válidos del ciclo de vida de una reservación y borrado seguro de clientes.",
    f"{TOTAL_OK} pruebas automatizadas con JUnit 5 en tres niveles; Javadoc; proyecto listo para IntelliJ; scripts de compilación para Windows y Linux/macOS.",
    "Modo --eco para ejecutar el programa con entradas de un archivo y reproducir demostraciones.",
])

# ============================================================ 9. CONCLUSIONES
H1("9. Conclusiones")
P("El sistema cumple todos los módulos y los requisitos de POO del enunciado y añade funciones de valor para un hotel real. "
  "El diseño con una clase abstracta y una interfaz hizo que agregar descuentos distintos por tipo de habitación fuera "
  "cuestión de sobrescribir un método, sin condicionales repartidos por el programa; la composición en Reservacion concentró "
  "el cálculo del costo en un solo lugar; y las excepciones personalizadas permitieron que el menú muestre mensajes "
  "claros sin que el programa se cierre.")
P("Lo más importante que aprendí es que la validación debe vivir en el modelo (los setters), que la lógica de negocio debe "
  "estar separada de la consola para poder probarla de forma automática, y que las pruebas dan confianza para cambiar el "
  "código. Las 71 pruebas permitieron detectar a tiempo errores de fechas y de estados.")
P("**Mejoras futuras:** interfaz gráfica (Swing o JavaFX), base de datos en lugar de archivos de texto, usuarios con "
  "contraseña, reservaciones para varias habitaciones a la vez, pagos y exportar reportes a PDF.")

# ============================================================ ANEXOS
H1("Anexo A. Lista completa de pruebas automatizadas")
NOMBRES = {"ClienteTest": "Unidad — Cliente", "HabitacionTest": "Unidad — Habitaciones", "ReservacionTest": "Unidad — Reservacion",
           "ArchivoManagerTest": "Unidad — ArchivoManager", "HotelTest": "Integración — Hotel", "SistemaTest": "Sistema — Menu completo"}
for clase in ("ClienteTest", "HabitacionTest", "ReservacionTest", "ArchivoManagerTest", "HotelTest", "SistemaTest"):
    H3(f"{clase} — {NOMBRES[clase]} ({len(CLASES_T[clase])} pruebas)")
    T(["#", "Prueba", "Resultado"], [[str(i), n, "✔ Exitosa"] for i, n in enumerate(sorted(CLASES_T[clase]), 1)],
      anchos=[0.4, 5.1, 1.0], tam=8.5)

H1("Anexo B. Estructura de archivos del proyecto entregado", salto=True)
filas = []
for f in sorted(SRC + TST):
    rel = os.path.relpath(f, RAIZ)
    filas.append([rel, str(loc(rel))])
filas.append(["**Total**", f"**{LOC_SRC + LOC_TST:,}**"])
T(["Archivo", "Líneas"], filas, anchos=[5.4, 1.1], titulo="Archivos de código fuente y de prueba", tam=8.5)
CODE("""hotel/
├── src/ …              código fuente (5 paquetes)
├── test/ …             pruebas JUnit
├── lib/junit-console.jar
├── datos/              datos del programa (se crea al guardar)
├── docs/
│   ├── Proyecto_Final_COMP2400_Sistema_Hotel.docx / .pdf   este informe
│   ├── diagramas/      UML y diagramas de flujo (PNG)
│   ├── capturas/       capturas de consola y de código (PNG)
│   ├── salidas/        salidas reales del programa (texto)
│   ├── datos_ejemplo/  archivos .txt de ejemplo generados por el programa
│   ├── javadoc/        documentación HTML
│   └── herramientas/   scripts que generan diagramas, capturas e informe
├── hotel.iml, .idea/   proyecto de IntelliJ IDEA
├── compilar.sh/.bat · ejecutar.sh/.bat · probar.sh
└── README.md""")
