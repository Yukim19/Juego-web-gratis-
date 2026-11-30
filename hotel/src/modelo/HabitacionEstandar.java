package modelo;

/**
 * Habitación Estándar: una cama y aire acondicionado.
 */
public class HabitacionEstandar extends Habitacion {

    /** Precio por defecto por noche. */
    public static final double PRECIO_BASE = 85.00;

    /** Constructor con precio base. */
    public HabitacionEstandar(int numero) {
        super(numero, PRECIO_BASE);
    }

    /** Constructor con precio personalizado (sobrecarga). */
    public HabitacionEstandar(int numero, double precio) {
        super(numero, precio);
    }

    @Override
    public String getTipo() {
        return "Estándar";
    }

    @Override
    public String[] getCaracteristicas() {
        return new String[]{"Una cama", "Aire acondicionado"};
    }

    @Override
    public int getCapacidad() {
        return 2;
    }

    @Override
    public void mostrarDetalles() {
        imprimirDetallesComunes();
    }
}
