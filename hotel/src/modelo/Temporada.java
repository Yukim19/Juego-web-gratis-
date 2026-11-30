package modelo;

import java.time.LocalDate;
import java.time.Month;

/**
 * EXTENSIÓN: tarifa por temporada. En temporada alta (diciembre, enero, junio
 * y julio) cada noche tiene un recargo del 20 %.
 */
public enum Temporada {
    ALTA("Alta", 1.20),
    BAJA("Baja", 1.00);

    private final String nombre;
    private final double factor;

    Temporada(String nombre, double factor) {
        this.nombre = nombre;
        this.factor = factor;
    }

    public double getFactor() {
        return factor;
    }

    /**
     * Determina la temporada de una fecha.
     *
     * @param fecha noche a evaluar
     * @return ALTA para dic/ene/jun/jul; BAJA en el resto del año
     */
    public static Temporada de(LocalDate fecha) {
        Month m = fecha.getMonth();
        boolean alta = m == Month.DECEMBER || m == Month.JANUARY
                || m == Month.JUNE || m == Month.JULY;
        return alta ? ALTA : BAJA;
    }

    @Override
    public String toString() {
        return nombre;
    }
}
