package modelo;

/**
 * Interfaz implementada por todo objeto al que se le pueda calcular un costo
 * (habitaciones y reservaciones).
 */
public interface Facturable {

    /**
     * Calcula el costo del objeto.
     *
     * @return costo en dólares
     */
    double calcularCosto();
}
