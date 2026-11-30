package modelo;

/**
 * EXTENSIÓN: servicios adicionales que el huésped puede añadir a su reservación.
 * Cada servicio se cobra una sola vez por estadía.
 */
public enum ServicioExtra {
    DESAYUNO("Desayuno buffet", 15.00),
    SPA("Spa y masaje", 60.00),
    LAVANDERIA("Lavandería", 10.00),
    TRANSPORTE("Transporte al aeropuerto", 25.00);

    private final String descripcion;
    private final double precio;

    ServicioExtra(String descripcion, double precio) {
        this.descripcion = descripcion;
        this.precio = precio;
    }

    public String getDescripcion() {
        return descripcion;
    }

    public double getPrecio() {
        return precio;
    }

    @Override
    public String toString() {
        return String.format("%s ($%.2f)", descripcion, precio);
    }
}
