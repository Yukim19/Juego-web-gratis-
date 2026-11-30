package modelo;

import excepciones.DatosInvalidosException;

/**
 * Clase ABSTRACTA que representa una habitación del hotel.
 * <p>
 * Las subclases (HabitacionEstandar, HabitacionDeluxe, Suite) implementan los
 * métodos abstractos, lo que permite POLIMORFISMO:
 * <pre>
 *   Habitacion h = new Suite(301);
 *   h.mostrarDetalles();   // ejecuta la versión de Suite
 * </pre>
 * Implementa la interfaz {@link Facturable}.
 * <p>
 * Nota de diseño: los atributos son privados (requisito de encapsulación) y las
 * subclases los usan mediante getters protegidos/públicos.
 */
public abstract class Habitacion implements Facturable {

    private int numero;
    private double precio;
    private EstadoHabitacion estado = EstadoHabitacion.DISPONIBLE;

    /**
     * @param numero número de habitación (mayor que 0)
     * @param precio precio por noche (mayor que 0)
     */
    protected Habitacion(int numero, double precio) {
        setNumero(numero);
        setPrecio(precio);
    }

    public int getNumero() {
        return numero;
    }

    public void setNumero(int numero) {
        if (numero <= 0) {
            throw new DatosInvalidosException("El número de habitación debe ser mayor que cero.");
        }
        this.numero = numero;
    }

    public double getPrecio() {
        return precio;
    }

    public void setPrecio(double precio) {
        if (precio <= 0 || Double.isNaN(precio) || Double.isInfinite(precio)) {
            throw new DatosInvalidosException("El precio por noche debe ser mayor que cero.");
        }
        this.precio = precio;
    }

    public EstadoHabitacion getEstado() {
        return estado;
    }

    public void setEstado(EstadoHabitacion estado) {
        if (estado == null) {
            throw new DatosInvalidosException("El estado de la habitación no puede ser nulo.");
        }
        this.estado = estado;
    }

    public boolean estaDisponible() {
        return estado == EstadoHabitacion.DISPONIBLE;
    }

    // ---------- métodos abstractos (los define cada tipo de habitación) ----------

    /** Muestra por pantalla los detalles de la habitación (varía por tipo). */
    public abstract void mostrarDetalles();

    /** @return nombre del tipo: "Estándar", "Deluxe" o "Suite" */
    public abstract String getTipo();

    /** @return lista de comodidades que incluye */
    public abstract String[] getCaracteristicas();

    /** @return cantidad de huéspedes que admite */
    public abstract int getCapacidad();

    /**
     * Descuento (0.0 - 1.0) por estadía larga. Por defecto no hay descuento;
     * las subclases lo SOBRESCRIBEN (polimorfismo).
     */
    public double getDescuentoEstadia(int noches) {
        return 0.0;
    }

    // ---------- Facturable + sobrecarga de métodos ----------

    /** Costo de UNA noche (implementación de {@link Facturable}). */
    @Override
    public double calcularCosto() {
        return precio;
    }

    /** SOBRECARGA 1: costo de varias noches aplicando el descuento propio del tipo. */
    public double calcularCostoEstadia(int noches) {
        return calcularCostoEstadia(noches, getDescuentoEstadia(noches));
    }

    /** SOBRECARGA 2: costo de varias noches con un descuento específico (0.0 - 1.0). */
    public double calcularCostoEstadia(int noches, double descuento) {
        if (noches <= 0) {
            throw new DatosInvalidosException("Las noches deben ser mayor que cero.");
        }
        if (descuento < 0 || descuento > 1) {
            throw new DatosInvalidosException("El descuento debe estar entre 0 y 1.");
        }
        return precio * noches * (1 - descuento);
    }

    /** Línea resumida usada en reportes. */
    public String resumen() {
        return String.format("Hab. %-4d %-9s %-10s $%8.2f", numero, getTipo(), estado, precio);
    }

    /** Imprime los datos comunes; lo reutilizan las subclases en mostrarDetalles(). */
    protected void imprimirDetallesComunes() {
        System.out.println("Habitación #" + numero + " - " + getTipo());
        System.out.printf("  Precio por noche: $%.2f%n", precio);
        System.out.println("  Estado: " + estado);
        System.out.println("  Capacidad: " + getCapacidad() + " persona(s)");
        System.out.println("  Incluye: " + String.join(", ", getCaracteristicas()));
    }

    @Override
    public String toString() {
        return resumen();
    }
}
