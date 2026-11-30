package modelo;

/**
 * Suite: sala, cocina y balcón.
 * Descuento del 10 % en estadías de 7 noches o más.
 */
public class Suite extends Habitacion {

    public static final double PRECIO_BASE = 250.00;

    public Suite(int numero) {
        super(numero, PRECIO_BASE);
    }

    public Suite(int numero, double precio) {
        super(numero, precio);
    }

    @Override
    public String getTipo() {
        return "Suite";
    }

    @Override
    public String[] getCaracteristicas() {
        return new String[]{"Sala", "Cocina", "Balcón"};
    }

    @Override
    public int getCapacidad() {
        return 6;
    }

    @Override
    public double getDescuentoEstadia(int noches) {
        return noches >= 7 ? 0.10 : 0.0;
    }

    @Override
    public void mostrarDetalles() {
        imprimirDetallesComunes();
        System.out.println("  Promoción: 10% de descuento desde 7 noches.");
        System.out.println("  Categoría: la más exclusiva del hotel.");
    }
}
