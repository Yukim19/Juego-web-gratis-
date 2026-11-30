package modelo;

/**
 * Estado en que puede estar una habitación del hotel.
 */
public enum EstadoHabitacion {
    DISPONIBLE("Disponible"),
    OCUPADA("Ocupada");

    private final String etiqueta;

    EstadoHabitacion(String etiqueta) {
        this.etiqueta = etiqueta;
    }

    /** @return texto legible para mostrar al usuario. */
    public String getEtiqueta() {
        return etiqueta;
    }

    @Override
    public String toString() {
        return etiqueta;
    }
}
