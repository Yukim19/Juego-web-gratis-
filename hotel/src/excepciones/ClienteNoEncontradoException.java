package excepciones;

/**
 * Se lanza cuando se busca un cliente cuyo número no existe.
 */
public class ClienteNoEncontradoException extends Exception {
    private static final long serialVersionUID = 1L;

    public ClienteNoEncontradoException(String mensaje) {
        super(mensaje);
    }
}
