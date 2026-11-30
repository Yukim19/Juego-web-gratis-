package excepciones;

/**
 * Se lanza cuando una operación no es válida para el estado actual (p. ej. check-out sin check-in).
 */
public class OperacionInvalidaException extends Exception {
    private static final long serialVersionUID = 1L;

    public OperacionInvalidaException(String mensaje) {
        super(mensaje);
    }
}
