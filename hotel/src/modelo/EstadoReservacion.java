package modelo;

/**
 * Ciclo de vida de una reservación:
 * CONFIRMADA -> ACTIVA (check-in) -> FINALIZADA (check-out), o CANCELADA.
 */
public enum EstadoReservacion {
    CONFIRMADA("Confirmada"),
    ACTIVA("Activa (hospedado)"),
    FINALIZADA("Finalizada"),
    CANCELADA("Cancelada");

    private final String etiqueta;

    EstadoReservacion(String etiqueta) {
        this.etiqueta = etiqueta;
    }

    public String getEtiqueta() {
        return etiqueta;
    }

    @Override
    public String toString() {
        return etiqueta;
    }
}
