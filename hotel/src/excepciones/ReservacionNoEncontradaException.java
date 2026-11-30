package excepciones;

/**
 * Se lanza cuando se busca una reservación que no existe.
 */
public class ReservacionNoEncontradaException extends Exception {
    private static final long serialVersionUID = 1L;

    public ReservacionNoEncontradaException(String mensaje) {
        super(mensaje);
    }
}
