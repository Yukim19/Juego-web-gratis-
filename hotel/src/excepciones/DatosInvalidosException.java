package excepciones;

/**
 * Se lanza desde los setters/constructores cuando un dato no pasa la validación básica.
 */
public class DatosInvalidosException extends RuntimeException {
    private static final long serialVersionUID = 1L;

    public DatosInvalidosException(String mensaje) {
        super(mensaje);
    }
}
