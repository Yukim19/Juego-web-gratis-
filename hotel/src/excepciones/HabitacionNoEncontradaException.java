package excepciones;

/**
 * Se lanza cuando se busca una habitación cuyo número no existe.
 */
public class HabitacionNoEncontradaException extends Exception {
    private static final long serialVersionUID = 1L;

    public HabitacionNoEncontradaException(String mensaje) {
        super(mensaje);
    }
}
