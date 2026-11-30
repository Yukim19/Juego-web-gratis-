package principal;

import excepciones.ClienteNoEncontradoException;
import excepciones.DatosInvalidosException;
import excepciones.HabitacionNoDisponibleException;
import excepciones.HabitacionNoEncontradaException;
import excepciones.OperacionInvalidaException;
import excepciones.ReservacionNoEncontradaException;
import modelo.Cliente;
import modelo.Habitacion;
import modelo.Reservacion;
import modelo.ServicioExtra;
import servicio.Hotel;

import java.io.File;
import java.io.IOException;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;
import java.util.ArrayList;
import java.util.List;
import java.util.NoSuchElementException;
import java.util.Scanner;

/**
 * Interfaz de consola del sistema. Toda la lectura se hace con un {@link Scanner}
 * recibido por parámetro, lo que permite probar el menú con entradas simuladas.
 */
public class Menu {

    private static final String BARRA = "=".repeat(33);
    private static final DateTimeFormatter FORMATO_LATINO = DateTimeFormatter.ofPattern("d/M/yyyy");

    private final Hotel hotel;
    private final Scanner in;
    private final boolean eco;

    public Menu(Hotel hotel, Scanner in) {
        this(hotel, in, false);
    }

    /**
     * @param eco si es true, cada línea leída se imprime en pantalla (útil cuando la
     *            entrada viene de un archivo o de pruebas y no se ve lo que se "escribe")
     */
    public Menu(Hotel hotel, Scanner in, boolean eco) {
        this.hotel = hotel;
        this.in = in;
        this.eco = eco;
    }

    /** Ciclo principal del programa. */
    public void iniciar() {
        boolean salir = false;
        try {
            while (!salir) {
                mostrarMenuPrincipal();
                switch (leerEntero("Seleccione una opción: ")) {
                    case 1:
                        menuClientes();
                        break;
                    case 2:
                        menuHabitaciones();
                        break;
                    case 3:
                        menuReservaciones();
                        break;
                    case 4:
                        hacerCheckIn();
                        break;
                    case 5:
                        hacerCheckOut();
                        break;
                    case 6:
                        menuReportes();
                        break;
                    case 7:
                        guardar();
                        break;
                    case 8:
                        salir = confirmarSalida();
                        break;
                    default:
                        System.out.println("Opción inválida. Intente de nuevo.");
                }
            }
        } catch (NoSuchElementException e) {
            System.out.println("\n(Fin de la entrada de datos)");
        }
        System.out.println("¡Gracias por usar el sistema! Hasta pronto.");
    }

    private void mostrarMenuPrincipal() {
        System.out.println();
        System.out.println(BARRA);
        System.out.println("SISTEMA DE RESERVACIONES HOTEL");
        System.out.println(BARRA);
        System.out.println();
        System.out.println("1. Gestionar Clientes");
        System.out.println("2. Gestionar Habitaciones");
        System.out.println("3. Crear Reservación");
        System.out.println("4. Check-in");
        System.out.println("5. Check-out");
        System.out.println("6. Reportes");
        System.out.println("7. Guardar Información");
        System.out.println("8. Salir");
        System.out.println();
    }

    // ------------------------------------------------------------------ clientes

    private void menuClientes() {
        boolean volver = false;
        while (!volver) {
            System.out.println("\n--- GESTIÓN DE CLIENTES ---");
            System.out.println("1. Registrar cliente");
            System.out.println("2. Modificar información");
            System.out.println("3. Consultar cliente (por número)");
            System.out.println("4. Buscar cliente por nombre");
            System.out.println("5. Eliminar cliente");
            System.out.println("0. Volver");
            switch (leerEntero("Opción: ")) {
                case 1:
                    registrarCliente();
                    break;
                case 2:
                    modificarCliente();
                    break;
                case 3:
                    consultarCliente();
                    break;
                case 4:
                    buscarPorNombre();
                    break;
                case 5:
                    eliminarCliente();
                    break;
                case 0:
                    volver = true;
                    break;
                default:
                    System.out.println("Opción inválida.");
            }
        }
    }

    private void registrarCliente() {
        try {
            String nombre = leerTexto("Nombre completo: ");
            String tel = leerTexto("Teléfono: ");
            String email = leerTexto("Correo electrónico: ");
            Cliente c = hotel.registrarCliente(nombre, tel, email);
            System.out.println("✔ Cliente registrado: " + c);
        } catch (DatosInvalidosException e) {
            System.out.println("✘ Datos inválidos: " + e.getMessage());
        }
    }

    private void modificarCliente() {
        try {
            int id = leerEntero("Número de cliente: ");
            Cliente actual = hotel.buscarCliente(id);
            System.out.println("Actual: " + actual);
            String nombre = leerTexto("Nuevo nombre: ");
            String tel = leerTexto("Nuevo teléfono: ");
            String email = leerTexto("Nuevo correo: ");
            System.out.println("✔ Cliente actualizado: " + hotel.modificarCliente(id, nombre, tel, email));
        } catch (ClienteNoEncontradoException | DatosInvalidosException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private void consultarCliente() {
        try {
            System.out.println(hotel.buscarCliente(leerEntero("Número de cliente: ")));
        } catch (ClienteNoEncontradoException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private void buscarPorNombre() {
        Cliente[] encontrados = hotel.buscarClientesPorNombre(leerTexto("Texto a buscar en el nombre: "));
        if (encontrados.length == 0) {
            System.out.println("No se encontraron clientes.");
        }
        for (Cliente c : encontrados) {
            System.out.println(c);
        }
    }

    private void eliminarCliente() {
        try {
            int id = leerEntero("Número de cliente a eliminar: ");
            Cliente c = hotel.buscarCliente(id);
            if (leerTexto("¿Eliminar a " + c.getNombre() + "? (s/n): ").equalsIgnoreCase("s")) {
                hotel.eliminarCliente(id);
                System.out.println("✔ Cliente eliminado.");
            } else {
                System.out.println("Operación cancelada.");
            }
        } catch (ClienteNoEncontradoException | OperacionInvalidaException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    // -------------------------------------------------------------- habitaciones

    private void menuHabitaciones() {
        boolean volver = false;
        while (!volver) {
            System.out.println("\n--- GESTIÓN DE HABITACIONES ---");
            System.out.println("1. Registrar habitación");
            System.out.println("2. Ver detalles de una habitación");
            System.out.println("3. Listar habitaciones");
            System.out.println("4. Consultar disponibilidad por fechas");
            System.out.println("0. Volver");
            switch (leerEntero("Opción: ")) {
                case 1:
                    registrarHabitacion();
                    break;
                case 2:
                    verDetalles();
                    break;
                case 3:
                    System.out.print(hotel.reporteHabitaciones());
                    break;
                case 4:
                    mostrarDisponibilidad();
                    break;
                case 0:
                    volver = true;
                    break;
                default:
                    System.out.println("Opción inválida.");
            }
        }
    }

    private void registrarHabitacion() {
        try {
            String tipo = leerTexto("Tipo (estandar / deluxe / suite): ");
            int numero = leerEntero("Número de habitación: ");
            double precio = leerDecimal("Precio por noche (0 = precio base del tipo): ");
            Habitacion h = hotel.registrarHabitacion(tipo, numero, precio);
            System.out.println("✔ Habitación registrada: " + h);
        } catch (OperacionInvalidaException | DatosInvalidosException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private void verDetalles() {
        try {
            Habitacion h = hotel.buscarHabitacion(leerEntero("Número de habitación: "));
            h.mostrarDetalles(); // polimorfismo: cada tipo imprime lo suyo
        } catch (HabitacionNoEncontradaException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private void mostrarDisponibilidad() {
        try {
            LocalDate entrada = leerFecha("Fecha de entrada (aaaa-mm-dd o d/m/aaaa): ");
            LocalDate salida = leerFecha("Fecha de salida: ");
            Habitacion[] libres = hotel.habitacionesDisponibles(entrada, salida);
            System.out.println("Habitaciones disponibles del " + entrada + " al " + salida + ":");
            if (libres.length == 0) {
                System.out.println("  (ninguna)");
            }
            for (Habitacion h : libres) {
                System.out.println("  " + h.resumen());
            }
        } catch (DatosInvalidosException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    // -------------------------------------------------------------- reservaciones

    private void menuReservaciones() {
        boolean volver = false;
        while (!volver) {
            System.out.println("\n--- RESERVACIONES ---");
            System.out.println("1. Crear reservación");
            System.out.println("2. Cancelar reservación");
            System.out.println("3. Consultar reservación");
            System.out.println("4. Mostrar disponibilidad");
            System.out.println("5. Agregar servicio extra a una reservación");
            System.out.println("0. Volver");
            switch (leerEntero("Opción: ")) {
                case 1:
                    crearReservacion();
                    break;
                case 2:
                    cancelarReservacion();
                    break;
                case 3:
                    consultarReservacion();
                    break;
                case 4:
                    mostrarDisponibilidad();
                    break;
                case 5:
                    agregarServicio();
                    break;
                case 0:
                    volver = true;
                    break;
                default:
                    System.out.println("Opción inválida.");
            }
        }
    }

    private void crearReservacion() {
        try {
            int idCliente = leerEntero("Número de cliente: ");
            hotel.buscarCliente(idCliente); // falla pronto si no existe
            LocalDate entrada = leerFecha("Fecha de entrada (aaaa-mm-dd o d/m/aaaa): ");
            LocalDate salida = leerFecha("Fecha de salida: ");
            Habitacion[] libres = hotel.habitacionesDisponibles(entrada, salida);
            if (libres.length == 0) {
                System.out.println("✘ No hay habitaciones disponibles en esas fechas.");
                return;
            }
            System.out.println("Habitaciones disponibles:");
            for (Habitacion h : libres) {
                System.out.println("  " + h.resumen());
            }
            int numHab = leerEntero("Número de habitación a reservar: ");
            List<ServicioExtra> servicios = leerServicios();
            Reservacion r = hotel.crearReservacion(idCliente, numHab, entrada, salida, servicios);
            System.out.println("✔ Reservación creada: " + r);
            System.out.printf("  Costo estimado: $%.2f (incluye impuesto)%n", r.calcularCosto());
        } catch (ClienteNoEncontradoException | HabitacionNoEncontradaException
                | HabitacionNoDisponibleException | OperacionInvalidaException
                | DatosInvalidosException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private List<ServicioExtra> leerServicios() {
        List<ServicioExtra> lista = new ArrayList<>();
        System.out.println("Servicios extra (opcional):");
        ServicioExtra[] todos = ServicioExtra.values();
        for (int i = 0; i < todos.length; i++) {
            System.out.println("  " + (i + 1) + ". " + todos[i]);
        }
        String texto = leerTexto("Números separados por coma (Enter = ninguno): ");
        if (!texto.isEmpty()) {
            for (String t : texto.split(",")) {
                try {
                    int n = Integer.parseInt(t.trim());
                    if (n >= 1 && n <= todos.length) {
                        lista.add(todos[n - 1]);
                    }
                } catch (NumberFormatException ignorada) {
                    System.out.println("  (se ignoró \"" + t.trim() + "\")");
                }
            }
        }
        return lista;
    }

    private void cancelarReservacion() {
        try {
            Reservacion r = hotel.cancelarReservacion(leerEntero("Número de reservación: "));
            System.out.println("✔ Reservación cancelada: " + r);
        } catch (ReservacionNoEncontradaException | OperacionInvalidaException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private void consultarReservacion() {
        try {
            Reservacion r = hotel.buscarReservacion(leerEntero("Número de reservación: "));
            System.out.println(r);
            System.out.println("  Cliente: " + r.getCliente());
            System.out.printf("  Noches: %d | Costo estimado: $%.2f%n", r.getNoches(), r.calcularCosto());
            if (!r.getServicios().isEmpty()) {
                System.out.println("  Servicios: " + r.getServicios());
            }
        } catch (ReservacionNoEncontradaException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private void agregarServicio() {
        try {
            int num = leerEntero("Número de reservación: ");
            hotel.buscarReservacion(num);
            List<ServicioExtra> extras = leerServicios();
            for (ServicioExtra s : extras) {
                hotel.agregarServicio(num, s);
            }
            System.out.printf("✔ Nuevo costo estimado: $%.2f%n", hotel.buscarReservacion(num).calcularCosto());
        } catch (ReservacionNoEncontradaException | OperacionInvalidaException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    // ------------------------------------------------------------ check-in / out

    private void hacerCheckIn() {
        try {
            Reservacion r = hotel.checkIn(leerEntero("Número de reservación: "));
            System.out.println("✔ Check-in realizado. Habitación " + r.getHabitacion().getNumero()
                    + " ahora está " + r.getHabitacion().getEstado() + ".");
            System.out.println("  " + r.getCliente().getNombre() + " quedó registrado como hospedado.");
        } catch (ReservacionNoEncontradaException | OperacionInvalidaException
                | HabitacionNoDisponibleException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    private void hacerCheckOut() {
        try {
            Reservacion r = hotel.checkOut(leerEntero("Número de reservación: "));
            System.out.println("✔ Check-out realizado. Habitación " + r.getHabitacion().getNumero()
                    + " ahora está " + r.getHabitacion().getEstado() + ".");
            System.out.print(r.generarFactura());
            File f = new File(hotel.getCarpetaDatos(), "facturas/factura_" + r.getNumero() + ".txt");
            System.out.println("Factura guardada en: " + f.getPath());
        } catch (ReservacionNoEncontradaException | OperacionInvalidaException e) {
            System.out.println("✘ " + e.getMessage());
        }
    }

    // ------------------------------------------------------------------- reportes

    private void menuReportes() {
        boolean volver = false;
        while (!volver) {
            System.out.println("\n--- REPORTES ---");
            System.out.println("1. Reporte de habitaciones");
            System.out.println("2. Reporte de clientes");
            System.out.println("3. Reporte de reservaciones");
            System.out.println("4. Reporte de ingresos");
            System.out.println("5. Ocupación actual");
            System.out.println("0. Volver");
            switch (leerEntero("Opción: ")) {
                case 1:
                    System.out.print(hotel.reporteHabitaciones());
                    break;
                case 2:
                    System.out.print(hotel.reporteClientes());
                    break;
                case 3:
                    System.out.print(hotel.reporteReservaciones());
                    break;
                case 4:
                    System.out.print(hotel.reporteIngresos());
                    break;
                case 5:
                    System.out.print(hotel.reporteOcupacion());
                    break;
                case 0:
                    volver = true;
                    break;
                default:
                    System.out.println("Opción inválida.");
            }
        }
    }

    // ------------------------------------------------------------------- guardado

    private void guardar() {
        try {
            hotel.guardar();
            System.out.println("✔ Información guardada en " + hotel.getCarpetaDatos().getPath() + "/");
        } catch (IOException e) {
            System.out.println("✘ Error al guardar: " + e.getMessage());
        }
    }

    private boolean confirmarSalida() {
        String r = leerTexto("¿Guardar los cambios antes de salir? (s/n): ");
        if (r.equalsIgnoreCase("s")) {
            guardar();
        }
        return true;
    }

    // --------------------------------------------------- utilidades de lectura

    private String leerTexto(String mensaje) {
        System.out.print(mensaje);
        String texto = in.nextLine().trim();
        if (eco) {
            System.out.println(texto);
        }
        return texto;
    }

    /** Pide un entero y repite hasta que el usuario escriba uno válido. */
    private int leerEntero(String mensaje) {
        while (true) {
            String t = leerTexto(mensaje);
            try {
                return Integer.parseInt(t);
            } catch (NumberFormatException e) {
                System.out.println("  Debe escribir un número entero.");
            }
        }
    }

    private double leerDecimal(String mensaje) {
        while (true) {
            String t = leerTexto(mensaje).replace(',', '.');
            try {
                return Double.parseDouble(t);
            } catch (NumberFormatException e) {
                System.out.println("  Debe escribir un número (ej. 99.50).");
            }
        }
    }

    /** Acepta aaaa-mm-dd o d/m/aaaa y repite hasta recibir una fecha válida. */
    private LocalDate leerFecha(String mensaje) {
        while (true) {
            String t = leerTexto(mensaje);
            try {
                return t.contains("/") ? LocalDate.parse(t, FORMATO_LATINO) : LocalDate.parse(t);
            } catch (DateTimeParseException e) {
                System.out.println("  Fecha inválida. Use aaaa-mm-dd o d/m/aaaa.");
            }
        }
    }
}
