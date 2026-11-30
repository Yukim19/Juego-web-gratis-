package modelo;

import excepciones.DatosInvalidosException;

import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/**
 * Reservación de una habitación por un cliente en un rango de fechas.
 * <p>
 * COMPOSICIÓN: contiene objetos de otras clases ({@link Cliente} y {@link Habitacion}).
 * Implementa {@link Facturable}: su costo incluye noches (con tarifa por temporada),
 * descuento por estadía larga, servicios extra e impuesto (IVU 11.5 %).
 */
public class Reservacion implements Facturable {

    /** Impuesto sobre ventas aplicado al subtotal (IVU de Puerto Rico). */
    public static final double IMPUESTO = 0.115;

    private int numero;
    private Cliente cliente;
    private Habitacion habitacion;
    private LocalDate fechaEntrada;
    private LocalDate fechaSalida;
    private EstadoReservacion estado = EstadoReservacion.CONFIRMADA;
    private final List<ServicioExtra> servicios = new ArrayList<>();
    /** Costo total congelado al hacer check-out (0 mientras no se haya cerrado). */
    private double costoFinal;

    /** Constructor básico. */
    public Reservacion(int numero, Cliente cliente, Habitacion habitacion,
                       LocalDate fechaEntrada, LocalDate fechaSalida) {
        setNumero(numero);
        setCliente(cliente);
        setHabitacion(habitacion);
        setFechas(fechaEntrada, fechaSalida);
    }

    /** Constructor con servicios extra incluidos (sobrecarga). */
    public Reservacion(int numero, Cliente cliente, Habitacion habitacion,
                       LocalDate fechaEntrada, LocalDate fechaSalida,
                       List<ServicioExtra> serviciosIniciales) {
        this(numero, cliente, habitacion, fechaEntrada, fechaSalida);
        if (serviciosIniciales != null) {
            for (ServicioExtra s : serviciosIniciales) {
                agregarServicio(s);
            }
        }
    }

    // ---------------- getters / setters con validación ----------------

    public int getNumero() {
        return numero;
    }

    public void setNumero(int numero) {
        if (numero <= 0) {
            throw new DatosInvalidosException("El número de reservación debe ser mayor que cero.");
        }
        this.numero = numero;
    }

    public Cliente getCliente() {
        return cliente;
    }

    public void setCliente(Cliente cliente) {
        if (cliente == null) {
            throw new DatosInvalidosException("La reservación necesita un cliente.");
        }
        this.cliente = cliente;
    }

    public Habitacion getHabitacion() {
        return habitacion;
    }

    public void setHabitacion(Habitacion habitacion) {
        if (habitacion == null) {
            throw new DatosInvalidosException("La reservación necesita una habitación.");
        }
        this.habitacion = habitacion;
    }

    public LocalDate getFechaEntrada() {
        return fechaEntrada;
    }

    public LocalDate getFechaSalida() {
        return fechaSalida;
    }

    /** Asigna ambas fechas a la vez para poder validar que la salida sea posterior a la entrada. */
    public void setFechas(LocalDate entrada, LocalDate salida) {
        if (entrada == null || salida == null) {
            throw new DatosInvalidosException("Las fechas de entrada y salida son obligatorias.");
        }
        if (!salida.isAfter(entrada)) {
            throw new DatosInvalidosException("La fecha de salida debe ser posterior a la de entrada.");
        }
        this.fechaEntrada = entrada;
        this.fechaSalida = salida;
    }

    public EstadoReservacion getEstado() {
        return estado;
    }

    public void setEstado(EstadoReservacion estado) {
        if (estado == null) {
            throw new DatosInvalidosException("El estado no puede ser nulo.");
        }
        this.estado = estado;
    }

    public List<ServicioExtra> getServicios() {
        return Collections.unmodifiableList(servicios);
    }

    public void agregarServicio(ServicioExtra servicio) {
        if (servicio == null) {
            throw new DatosInvalidosException("El servicio no puede ser nulo.");
        }
        if (!servicios.contains(servicio)) {
            servicios.add(servicio);
        }
    }

    public double getCostoFinal() {
        return costoFinal;
    }

    public void setCostoFinal(double costoFinal) {
        if (costoFinal < 0) {
            throw new DatosInvalidosException("El costo final no puede ser negativo.");
        }
        this.costoFinal = costoFinal;
    }

    /** @return true si la reservación bloquea la habitación (confirmada o activa). */
    public boolean estaVigente() {
        return estado == EstadoReservacion.CONFIRMADA || estado == EstadoReservacion.ACTIVA;
    }

    /**
     * Verifica si el rango [entrada, salida) choca con esta reservación.
     * El día de salida queda libre para que otro huésped entre ese mismo día.
     */
    public boolean seSolapaCon(LocalDate entrada, LocalDate salida) {
        return entrada.isBefore(fechaSalida) && salida.isAfter(fechaEntrada);
    }

    // ---------------- cálculo de costos ----------------

    public int getNoches() {
        return (int) ChronoUnit.DAYS.between(fechaEntrada, fechaSalida);
    }

    /** Suma noche por noche el precio de la habitación por el factor de temporada. */
    public double calcularSubtotalHabitacion() {
        double total = 0;
        for (LocalDate noche = fechaEntrada; noche.isBefore(fechaSalida); noche = noche.plusDays(1)) {
            total += habitacion.getPrecio() * Temporada.de(noche).getFactor();
        }
        return total;
    }

    /** Descuento por estadía larga; lo decide cada tipo de habitación (polimorfismo). */
    public double calcularDescuento() {
        return calcularSubtotalHabitacion() * habitacion.getDescuentoEstadia(getNoches());
    }

    public double calcularServicios() {
        double total = 0;
        for (ServicioExtra s : servicios) {
            total += s.getPrecio();
        }
        return total;
    }

    public double calcularSubtotal() {
        return calcularSubtotalHabitacion() - calcularDescuento() + calcularServicios();
    }

    public double calcularImpuesto() {
        return calcularSubtotal() * IMPUESTO;
    }

    /** Costo total (subtotal + impuesto). Implementa {@link Facturable}. */
    @Override
    public double calcularCosto() {
        return calcularSubtotal() + calcularImpuesto();
    }

    /** Genera el texto de la factura (se imprime y se guarda en un archivo al hacer check-out). */
    public String generarFactura() {
        StringBuilder sb = new StringBuilder();
        String linea = "=".repeat(46);
        sb.append(linea).append('\n');
        sb.append("            FACTURA - HOTEL\n");
        sb.append(linea).append('\n');
        sb.append(String.format("Reservación #%d%n", numero));
        sb.append(String.format("Cliente:    %s (#%d)%n", cliente.getNombre(), cliente.getId()));
        sb.append(String.format("Habitación: %d - %s%n", habitacion.getNumero(), habitacion.getTipo()));
        sb.append(String.format("Entrada:    %s%n", fechaEntrada));
        sb.append(String.format("Salida:     %s  (%d noche%s)%n", fechaSalida, getNoches(), getNoches() == 1 ? "" : "s"));
        sb.append("-".repeat(46)).append('\n');
        sb.append(String.format("Habitación (tarifa por temporada)  $%9.2f%n", calcularSubtotalHabitacion()));
        double desc = calcularDescuento();
        if (desc > 0) {
            sb.append(String.format("Descuento por estadía larga       -$%9.2f%n", desc));
        }
        for (ServicioExtra s : servicios) {
            sb.append(String.format("%-34s $%9.2f%n", s.getDescripcion(), s.getPrecio()));
        }
        sb.append("-".repeat(46)).append('\n');
        sb.append(String.format("Subtotal                           $%9.2f%n", calcularSubtotal()));
        sb.append(String.format("IVU (%.1f%%)                        $%9.2f%n", IMPUESTO * 100, calcularImpuesto()));
        sb.append(String.format("TOTAL                              $%9.2f%n", calcularCosto()));
        sb.append(linea).append('\n');
        return sb.toString();
    }

    @Override
    public String toString() {
        return String.format("Reservación #%d | %s | Hab. %d (%s) | %s -> %s | %s",
                numero, cliente.getNombre(), habitacion.getNumero(), habitacion.getTipo(),
                fechaEntrada, fechaSalida, estado);
    }
}
