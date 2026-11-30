package servicio;

import excepciones.ClienteNoEncontradoException;
import excepciones.DatosInvalidosException;
import excepciones.HabitacionNoDisponibleException;
import excepciones.HabitacionNoEncontradaException;
import excepciones.OperacionInvalidaException;
import excepciones.ReservacionNoEncontradaException;
import modelo.Cliente;
import modelo.EstadoHabitacion;
import modelo.EstadoReservacion;
import modelo.Habitacion;
import modelo.HabitacionDeluxe;
import modelo.HabitacionEstandar;
import modelo.Reservacion;
import modelo.ServicioExtra;
import modelo.Suite;
import persistencia.ArchivoManager;

import java.io.File;
import java.io.IOException;
import java.time.LocalDate;
import java.util.Arrays;
import java.util.List;

/**
 * Clase de servicio que concentra la lógica de negocio del hotel.
 * <p>
 * Guarda sus datos en ARREGLOS DE OBJETOS (Cliente[], Habitacion[], Reservacion[])
 * que crecen automáticamente con {@link Arrays#copyOf}. Cada arreglo tiene un
 * contador con la cantidad real de elementos.
 */
public class Hotel {

    private static final int CAPACIDAD_INICIAL = 10;

    private Cliente[] clientes = new Cliente[CAPACIDAD_INICIAL];
    private int totalClientes = 0;

    private Habitacion[] habitaciones = new Habitacion[CAPACIDAD_INICIAL];
    private int totalHabitaciones = 0;

    private Reservacion[] reservaciones = new Reservacion[CAPACIDAD_INICIAL];
    private int totalReservaciones = 0;

    private int siguienteIdCliente = 1;
    private int siguienteNumeroReservacion = 1000;

    private final ArchivoManager archivos;

    /** @param archivos administrador de persistencia (carpeta de datos) */
    public Hotel(ArchivoManager archivos) {
        this.archivos = archivos;
    }

    public ArchivoManager getArchivos() {
        return archivos;
    }

    /** Fecha actual; método separado para poder sustituirlo en pruebas. */
    protected LocalDate hoy() {
        return LocalDate.now();
    }

    // =========================================================== MÓDULO 1: CLIENTES

    /** Registra un cliente nuevo y le asigna el siguiente número. */
    public Cliente registrarCliente(String nombre, String telefono, String email) {
        Cliente c = new Cliente(siguienteIdCliente, nombre, telefono, email);
        if (totalClientes == clientes.length) {
            clientes = Arrays.copyOf(clientes, clientes.length * 2);
        }
        clientes[totalClientes++] = c;
        siguienteIdCliente++;
        return c;
    }

    public Cliente buscarCliente(int id) throws ClienteNoEncontradoException {
        for (int i = 0; i < totalClientes; i++) {
            if (clientes[i].getId() == id) {
                return clientes[i];
            }
        }
        throw new ClienteNoEncontradoException("No existe un cliente con el número " + id + ".");
    }

    /** EXTENSIÓN: busca clientes cuyo nombre contenga el texto (sin distinguir mayúsculas). */
    public Cliente[] buscarClientesPorNombre(String texto) {
        Cliente[] encontrados = new Cliente[0];
        String t = texto == null ? "" : texto.trim().toLowerCase();
        for (int i = 0; i < totalClientes; i++) {
            if (clientes[i].getNombre().toLowerCase().contains(t)) {
                encontrados = Arrays.copyOf(encontrados, encontrados.length + 1);
                encontrados[encontrados.length - 1] = clientes[i];
            }
        }
        return encontrados;
    }

    /** Modifica los datos de un cliente. Si falla una validación no cambia nada. */
    public Cliente modificarCliente(int id, String nombre, String telefono, String email)
            throws ClienteNoEncontradoException {
        Cliente c = buscarCliente(id);
        // Se valida primero sobre una copia para no dejar el objeto a medias.
        new Cliente(id, nombre, telefono, email);
        c.setNombre(nombre);
        c.setTelefono(telefono);
        c.setEmail(email);
        return c;
    }

    /** Elimina un cliente; no se permite si tiene reservaciones vigentes. */
    public void eliminarCliente(int id) throws ClienteNoEncontradoException, OperacionInvalidaException {
        Cliente c = buscarCliente(id);
        for (int i = 0; i < totalReservaciones; i++) {
            if (reservaciones[i].getCliente() == c && reservaciones[i].estaVigente()) {
                throw new OperacionInvalidaException("El cliente tiene reservaciones vigentes (#"
                        + reservaciones[i].getNumero() + "); cancélelas o finalícelas primero.");
            }
        }
        int pos = 0;
        while (clientes[pos] != c) {
            pos++;
        }
        for (int i = pos; i < totalClientes - 1; i++) {
            clientes[i] = clientes[i + 1];
        }
        clientes[--totalClientes] = null;
    }

    public Cliente[] getClientes() {
        return Arrays.copyOf(clientes, totalClientes);
    }

    // ====================================================== MÓDULO 2: HABITACIONES

    /**
     * Registra una habitación según su tipo.
     *
     * @param tipo   "estandar", "deluxe" o "suite" (sin importar mayúsculas ni tilde)
     * @param numero número de habitación
     * @param precio precio por noche; si es 0 o menos se usa el precio base del tipo
     */
    public Habitacion registrarHabitacion(String tipo, int numero, double precio)
            throws OperacionInvalidaException {
        String t = tipo == null ? "" : tipo.trim().toLowerCase()
                .replace('á', 'a').replace('é', 'e');
        Habitacion h;
        switch (t) {
            case "estandar":
                h = precio > 0 ? new HabitacionEstandar(numero, precio) : new HabitacionEstandar(numero);
                break;
            case "deluxe":
                h = precio > 0 ? new HabitacionDeluxe(numero, precio) : new HabitacionDeluxe(numero);
                break;
            case "suite":
                h = precio > 0 ? new Suite(numero, precio) : new Suite(numero);
                break;
            default:
                throw new DatosInvalidosException("Tipo de habitación desconocido: " + tipo);
        }
        return registrarHabitacion(h);
    }

    /** Registra un objeto Habitacion ya creado (sobrecarga). */
    public Habitacion registrarHabitacion(Habitacion h) throws OperacionInvalidaException {
        for (int i = 0; i < totalHabitaciones; i++) {
            if (habitaciones[i].getNumero() == h.getNumero()) {
                throw new OperacionInvalidaException("Ya existe la habitación " + h.getNumero() + ".");
            }
        }
        if (totalHabitaciones == habitaciones.length) {
            habitaciones = Arrays.copyOf(habitaciones, habitaciones.length * 2);
        }
        habitaciones[totalHabitaciones++] = h;
        return h;
    }

    public Habitacion buscarHabitacion(int numero) throws HabitacionNoEncontradaException {
        for (int i = 0; i < totalHabitaciones; i++) {
            if (habitaciones[i].getNumero() == numero) {
                return habitaciones[i];
            }
        }
        throw new HabitacionNoEncontradaException("No existe la habitación " + numero + ".");
    }

    public Habitacion[] getHabitaciones() {
        return Arrays.copyOf(habitaciones, totalHabitaciones);
    }

    /** Siembra el inventario inicial del hotel (8 habitaciones) si todavía no hay ninguna. */
    public void cargarHabitacionesPorDefecto() {
        if (totalHabitaciones > 0) {
            return;
        }
        try {
            for (int n = 101; n <= 103; n++) {
                registrarHabitacion(new HabitacionEstandar(n));
            }
            for (int n = 201; n <= 203; n++) {
                registrarHabitacion(new HabitacionDeluxe(n));
            }
            registrarHabitacion(new Suite(301));
            registrarHabitacion(new Suite(302));
        } catch (OperacionInvalidaException e) {
            throw new IllegalStateException(e); // no puede ocurrir: arreglo vacío
        }
    }

    // ==================================================== MÓDULO 3: RESERVACIONES

    /** @return true si la habitación no tiene reservaciones vigentes que choquen con el rango */
    public boolean estaDisponibleEn(Habitacion h, LocalDate entrada, LocalDate salida) {
        for (int i = 0; i < totalReservaciones; i++) {
            Reservacion r = reservaciones[i];
            if (r.getHabitacion() == h && r.estaVigente() && r.seSolapaCon(entrada, salida)) {
                return false;
            }
        }
        return true;
    }

    /** Habitaciones libres para el rango de fechas (de cualquier tipo). */
    public Habitacion[] habitacionesDisponibles(LocalDate entrada, LocalDate salida) {
        return habitacionesDisponibles(entrada, salida, null);
    }

    /** Habitaciones libres para el rango de fechas, filtradas por tipo (null = todos). */
    public Habitacion[] habitacionesDisponibles(LocalDate entrada, LocalDate salida, String tipo) {
        if (entrada == null || salida == null || !salida.isAfter(entrada)) {
            throw new DatosInvalidosException("La fecha de salida debe ser posterior a la de entrada.");
        }
        Habitacion[] libres = new Habitacion[0];
        for (int i = 0; i < totalHabitaciones; i++) {
            Habitacion h = habitaciones[i];
            boolean tipoOk = tipo == null || h.getTipo().equalsIgnoreCase(tipo);
            if (tipoOk && estaDisponibleEn(h, entrada, salida)) {
                libres = Arrays.copyOf(libres, libres.length + 1);
                libres[libres.length - 1] = h;
            }
        }
        return libres;
    }

    /** Crea una reservación sin servicios extra. */
    public Reservacion crearReservacion(int idCliente, int numeroHabitacion,
                                        LocalDate entrada, LocalDate salida)
            throws ClienteNoEncontradoException, HabitacionNoEncontradaException,
            HabitacionNoDisponibleException, OperacionInvalidaException {
        return crearReservacion(idCliente, numeroHabitacion, entrada, salida, null);
    }

    /** Crea una reservación con servicios extra (sobrecarga). */
    public Reservacion crearReservacion(int idCliente, int numeroHabitacion,
                                        LocalDate entrada, LocalDate salida,
                                        List<ServicioExtra> servicios)
            throws ClienteNoEncontradoException, HabitacionNoEncontradaException,
            HabitacionNoDisponibleException, OperacionInvalidaException {
        Cliente c = buscarCliente(idCliente);
        Habitacion h = buscarHabitacion(numeroHabitacion);
        if (entrada != null && entrada.isBefore(hoy())) {
            throw new OperacionInvalidaException("La fecha de entrada no puede estar en el pasado.");
        }
        Reservacion r = new Reservacion(siguienteNumeroReservacion, c, h, entrada, salida, servicios);
        if (!estaDisponibleEn(h, entrada, salida)) {
            throw new HabitacionNoDisponibleException("La habitación " + numeroHabitacion
                    + " ya está reservada entre " + entrada + " y " + salida + ".");
        }
        if (totalReservaciones == reservaciones.length) {
            reservaciones = Arrays.copyOf(reservaciones, reservaciones.length * 2);
        }
        reservaciones[totalReservaciones++] = r;
        siguienteNumeroReservacion++;
        return r;
    }

    public Reservacion buscarReservacion(int numero) throws ReservacionNoEncontradaException {
        for (int i = 0; i < totalReservaciones; i++) {
            if (reservaciones[i].getNumero() == numero) {
                return reservaciones[i];
            }
        }
        throw new ReservacionNoEncontradaException("No existe la reservación #" + numero + ".");
    }

    /** Cancela una reservación que todavía no ha hecho check-in. */
    public Reservacion cancelarReservacion(int numero)
            throws ReservacionNoEncontradaException, OperacionInvalidaException {
        Reservacion r = buscarReservacion(numero);
        if (r.getEstado() != EstadoReservacion.CONFIRMADA) {
            throw new OperacionInvalidaException("Solo se pueden cancelar reservaciones confirmadas (estado actual: "
                    + r.getEstado() + ").");
        }
        r.setEstado(EstadoReservacion.CANCELADA);
        return r;
    }

    /** EXTENSIÓN: añade un servicio extra a una reservación confirmada o activa. */
    public Reservacion agregarServicio(int numero, ServicioExtra servicio)
            throws ReservacionNoEncontradaException, OperacionInvalidaException {
        Reservacion r = buscarReservacion(numero);
        if (!r.estaVigente()) {
            throw new OperacionInvalidaException("La reservación #" + numero + " ya no está vigente.");
        }
        r.agregarServicio(servicio);
        return r;
    }

    public Reservacion[] getReservaciones() {
        return Arrays.copyOf(reservaciones, totalReservaciones);
    }

    // ================================================== MÓDULO 4: CHECK-IN / OUT

    /**
     * Check-in: la habitación pasa a "Ocupada" y el cliente queda como hospedado.
     */
    public Reservacion checkIn(int numeroReservacion)
            throws ReservacionNoEncontradaException, OperacionInvalidaException,
            HabitacionNoDisponibleException {
        Reservacion r = buscarReservacion(numeroReservacion);
        if (r.getEstado() != EstadoReservacion.CONFIRMADA) {
            throw new OperacionInvalidaException("No se puede hacer check-in: la reservación está "
                    + r.getEstado() + ".");
        }
        if (r.getFechaEntrada().isAfter(hoy())) {
            throw new OperacionInvalidaException("Aún no es la fecha de entrada (" + r.getFechaEntrada() + ").");
        }
        Habitacion h = r.getHabitacion();
        if (!h.estaDisponible()) {
            throw new HabitacionNoDisponibleException("La habitación " + h.getNumero()
                    + " sigue ocupada por otro huésped.");
        }
        h.setEstado(EstadoHabitacion.OCUPADA);
        r.getCliente().setHospedado(true);
        r.setEstado(EstadoReservacion.ACTIVA);
        return r;
    }

    /**
     * Check-out: la habitación vuelve a "Disponible", se calcula el costo total
     * y se guarda la factura en datos/facturas/.
     */
    public Reservacion checkOut(int numeroReservacion)
            throws ReservacionNoEncontradaException, OperacionInvalidaException {
        Reservacion r = buscarReservacion(numeroReservacion);
        if (r.getEstado() != EstadoReservacion.ACTIVA) {
            throw new OperacionInvalidaException("No se puede hacer check-out: la reservación está "
                    + r.getEstado() + " (primero debe hacer check-in).");
        }
        r.getHabitacion().setEstado(EstadoHabitacion.DISPONIBLE);
        r.setEstado(EstadoReservacion.FINALIZADA);
        r.setCostoFinal(r.calcularCosto());
        // el cliente sigue hospedado solo si tiene otra reservación activa
        boolean otraActiva = false;
        for (int i = 0; i < totalReservaciones; i++) {
            if (reservaciones[i].getCliente() == r.getCliente()
                    && reservaciones[i].getEstado() == EstadoReservacion.ACTIVA) {
                otraActiva = true;
            }
        }
        r.getCliente().setHospedado(otraActiva);
        try {
            archivos.guardarFactura(r.getNumero(), r.generarFactura());
        } catch (IOException e) {
            throw new OperacionInvalidaException("Check-out realizado, pero no se pudo guardar la factura: "
                    + e.getMessage());
        }
        return r;
    }

    // ============================================================ MÓDULO 5: REPORTES

    public String reporteHabitaciones() {
        StringBuilder sb = new StringBuilder("REPORTE DE HABITACIONES\n");
        sb.append(String.format("%-10s %-10s %-11s %s%n", "Habitación", "Tipo", "Estado", "Precio"));
        sb.append("-".repeat(45)).append('\n');
        for (int i = 0; i < totalHabitaciones; i++) {
            Habitacion h = habitaciones[i];
            sb.append(String.format("%-10d %-10s %-11s $%.2f%n", h.getNumero(), h.getTipo(), h.getEstado(), h.getPrecio()));
        }
        sb.append("Total: ").append(totalHabitaciones).append(" habitaciones\n");
        return sb.toString();
    }

    public String reporteClientes() {
        StringBuilder sb = new StringBuilder("REPORTE DE CLIENTES\n");
        sb.append(String.format("%-4s %-28s %s%n", "ID", "Nombre", "Teléfono"));
        sb.append("-".repeat(52)).append('\n');
        for (int i = 0; i < totalClientes; i++) {
            Cliente c = clientes[i];
            sb.append(String.format("%-4d %-28s %s%n", c.getId(), c.getNombre(), c.getTelefono()));
        }
        sb.append("Total: ").append(totalClientes).append(" clientes\n");
        return sb.toString();
    }

    public String reporteReservaciones() {
        StringBuilder sb = new StringBuilder("REPORTE DE RESERVACIONES\n");
        sb.append(String.format("%-6s %-22s %-5s %-23s %s%n", "Reserv", "Cliente", "Hab.", "Fechas", "Estado"));
        sb.append("-".repeat(75)).append('\n');
        for (int i = 0; i < totalReservaciones; i++) {
            Reservacion r = reservaciones[i];
            sb.append(String.format("%-6d %-22s %-5d %-23s %s%n", r.getNumero(), r.getCliente().getNombre(),
                    r.getHabitacion().getNumero(), r.getFechaEntrada() + " a " + r.getFechaSalida(), r.getEstado()));
        }
        sb.append("Total: ").append(totalReservaciones).append(" reservaciones\n");
        return sb.toString();
    }

    /** EXTENSIÓN: ingresos de las estadías finalizadas, agrupados por tipo de habitación. */
    public String reporteIngresos() {
        double estandar = 0, deluxe = 0, suite = 0;
        int finalizadas = 0;
        for (int i = 0; i < totalReservaciones; i++) {
            Reservacion r = reservaciones[i];
            if (r.getEstado() == EstadoReservacion.FINALIZADA) {
                finalizadas++;
                switch (r.getHabitacion().getTipo()) {
                    case "Estándar":
                        estandar += r.getCostoFinal();
                        break;
                    case "Deluxe":
                        deluxe += r.getCostoFinal();
                        break;
                    default:
                        suite += r.getCostoFinal();
                }
            }
        }
        return "REPORTE DE INGRESOS (estadías finalizadas: " + finalizadas + ")\n"
                + String.format("Estándar: $%.2f%nDeluxe:   $%.2f%nSuite:    $%.2f%n", estandar, deluxe, suite)
                + String.format("TOTAL:    $%.2f%n", estandar + deluxe + suite);
    }

    /** EXTENSIÓN: porcentaje de habitaciones ocupadas en este momento. */
    public String reporteOcupacion() {
        int ocupadas = 0;
        for (int i = 0; i < totalHabitaciones; i++) {
            if (!habitaciones[i].estaDisponible()) {
                ocupadas++;
            }
        }
        double pct = totalHabitaciones == 0 ? 0 : 100.0 * ocupadas / totalHabitaciones;
        return String.format("OCUPACIÓN ACTUAL: %d de %d habitaciones (%.1f%%)%n", ocupadas, totalHabitaciones, pct);
    }

    // ============================================================== PERSISTENCIA

    /** Guarda clientes, habitaciones y reservaciones en archivos .txt. */
    public void guardar() throws IOException {
        archivos.guardarClientes(getClientes());
        archivos.guardarHabitaciones(getHabitaciones());
        archivos.guardarReservaciones(getReservaciones());
    }

    /**
     * Carga los datos desde los archivos. Reemplaza el contenido actual.
     *
     * @return true si se cargaron datos; false si no había archivos
     */
    public boolean cargar() throws IOException {
        if (!archivos.existenDatos()) {
            return false;
        }
        Cliente[] cs = archivos.cargarClientes();
        Habitacion[] hs = archivos.cargarHabitaciones();
        Reservacion[] rs = archivos.cargarReservaciones(cs, hs);
        clientes = Arrays.copyOf(cs, Math.max(CAPACIDAD_INICIAL, cs.length));
        totalClientes = cs.length;
        habitaciones = Arrays.copyOf(hs, Math.max(CAPACIDAD_INICIAL, hs.length));
        totalHabitaciones = hs.length;
        reservaciones = Arrays.copyOf(rs, Math.max(CAPACIDAD_INICIAL, rs.length));
        totalReservaciones = rs.length;
        siguienteIdCliente = 1;
        for (Cliente c : cs) {
            siguienteIdCliente = Math.max(siguienteIdCliente, c.getId() + 1);
        }
        siguienteNumeroReservacion = 1000;
        for (Reservacion r : rs) {
            siguienteNumeroReservacion = Math.max(siguienteNumeroReservacion, r.getNumero() + 1);
        }
        return true;
    }

    /** Ruta de la carpeta de datos (para mostrar al usuario). */
    public File getCarpetaDatos() {
        return archivos.getCarpeta();
    }
}
