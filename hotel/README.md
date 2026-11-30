# Sistema de Gestión de Reservaciones para un Hotel

Proyecto final de **COMP 2400 — Programación Orientada a Objetos en Java**
(Universidad Interamericana de Puerto Rico, Recinto de Fajardo).
Estudiante: Juan M. Cardona Montañez.

Aplicación de consola en Java que administra clientes, habitaciones (Estándar, Deluxe y Suite),
reservaciones, check-in / check-out y reportes, con persistencia en archivos de texto.

## Cómo abrirlo en IntelliJ IDEA
1. **File → Open** y elija esta carpeta (`hotel`, la que contiene `hotel.iml`).
2. Si lo pide: **File → Project Structure → Project → SDK** → un JDK 11 o superior.
3. Configuración **Main** → botón Run (Shift+F10) para usar el programa.
4. Configuración **Todas las pruebas** → Run para ejecutar las 71 pruebas JUnit.

## Desde la consola
```bash
./compilar.sh     # genera hotel.jar      (Windows: compilar.bat)
./ejecutar.sh     # ejecuta el programa   (Windows: ejecutar.bat)
./probar.sh       # compila y ejecuta las pruebas JUnit
```
Opciones: `java -jar hotel.jar [carpeta_de_datos] [--eco]`

## Estructura
| Carpeta | Contenido |
|---|---|
| `src/modelo` | Cliente, Habitacion (abstracta), HabitacionEstandar, HabitacionDeluxe, Suite, Reservacion, Facturable (interfaz) y enumeraciones |
| `src/excepciones` | 6 excepciones personalizadas |
| `src/persistencia` | ArchivoManager (BufferedReader/BufferedWriter) |
| `src/servicio` | Hotel (lógica de negocio, arreglos de objetos) |
| `src/principal` | Main y Menu (consola) |
| `test` | Pruebas JUnit 5: unidad, integración y sistema |
| `docs` | **Informe completo (Word y PDF)**, UML, diagramas de flujo, capturas, Javadoc |

## Documentación
El informe `docs/Proyecto_Final_COMP2400_Sistema_Hotel.docx` (y `.pdf`) contiene: definición del proyecto,
diagramas de flujo y UML, especificaciones técnicas, tabla IPO, algoritmos, código con capturas,
pruebas, manual técnico, manual de usuario y configuración. Los scripts de `docs/herramientas`
regeneran los diagramas, las capturas y el informe.
