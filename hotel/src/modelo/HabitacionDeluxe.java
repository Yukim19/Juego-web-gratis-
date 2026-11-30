package modelo;

/**
 * Habitación Deluxe: dos camas, balcón y aire acondicionado.
 * Descuento del 5 % en estadías de 5 noches o más.
 */
public class HabitacionDeluxe extends Habitacion {

    public static final double PRECIO_BASE = 140.00;

    public HabitacionDeluxe(int numero) {
        super(numero, PRECIO_BASE);
    }

    public HabitacionDeluxe(int numero, double precio) {
        super(numero, precio);
    }

    @Override
    public String getTipo() {
        return "Deluxe";
    }

    @Override
    public String[] getCaracteristicas() {
        return new String[]{"Dos camas", "Balcón", "Aire acondicionado"};
    }

    @Override
    public int getCapacidad() {
        return 4;
    }

    @Override
    public double getDescuentoEstadia(int noches) {
        return noches >= 5 ? 0.05 : 0.0;
    }

    @Override
    public void mostrarDetalles() {
        imprimirDetallesComunes();
        System.out.println("  Promoción: 5% de descuento desde 5 noches.");
    }
}
