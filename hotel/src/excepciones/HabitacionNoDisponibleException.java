package excepciones;

/**
 * Se lanza cuando una habitación no está libre para las fechas o el momento solicitado.
 */
public class HabitacionNoDisponibleException extends Exception {
    private static final long serialVersionUID = 1L;

    public HabitacionNoDisponibleException(String mensaje) {
        super(mensaje);
    }
}
