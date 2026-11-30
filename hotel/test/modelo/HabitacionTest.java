package modelo;

import excepciones.DatosInvalidosException;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.io.ByteArrayOutputStream;
import java.io.PrintStream;

import static org.junit.jupiter.api.Assertions.*;

/** PRUEBAS DE UNIDAD: jerarquía de habitaciones (herencia, polimorfismo, interfaz, sobrecarga). */
class HabitacionTest {

    @Test
    @DisplayName("Polimorfismo: la misma variable ejecuta la versión de cada subclase")
    void polimorfismo() {
        Habitacion[] hs = {new HabitacionEstandar(101), new HabitacionDeluxe(201), new Suite(301)};
        String[] tipos = {"Estándar", "Deluxe", "Suite"};
        for (int i = 0; i < hs.length; i++) {
            assertEquals(tipos[i], hs[i].getTipo());
        }
    }

    @Test
    void mostrarDetallesDependeDelTipo() {
        PrintStream original = System.out;
        ByteArrayOutputStream buffer = new ByteArrayOutputStream();
        System.setOut(new PrintStream(buffer, true));
        try {
            Habitacion h = new Suite(301);
            h.mostrarDetalles();
            h = new HabitacionDeluxe(201);
            h.mostrarDetalles();
        } finally {
            System.setOut(original);
        }
        String salida = buffer.toString();
        assertTrue(salida.contains("Sala, Cocina, Balcón"));
        assertTrue(salida.contains("Dos camas, Balcón, Aire acondicionado"));
    }

    @Test
    void caracteristicasSegunRequisitos() {
        assertArrayEquals(new String[]{"Una cama", "Aire acondicionado"}, new HabitacionEstandar(1).getCaracteristicas());
        assertArrayEquals(new String[]{"Dos camas", "Balcón", "Aire acondicionado"}, new HabitacionDeluxe(2).getCaracteristicas());
        assertArrayEquals(new String[]{"Sala", "Cocina", "Balcón"}, new Suite(3).getCaracteristicas());
    }

    @Test
    void estadoInicialDisponible() {
        Habitacion h = new HabitacionEstandar(101);
        assertEquals(EstadoHabitacion.DISPONIBLE, h.getEstado());
        assertTrue(h.estaDisponible());
        h.setEstado(EstadoHabitacion.OCUPADA);
        assertFalse(h.estaDisponible());
    }

    @Test
    void sobrecargaDeConstructoresUsaPrecioBaseOPersonalizado() {
        assertEquals(HabitacionEstandar.PRECIO_BASE, new HabitacionEstandar(1).getPrecio());
        assertEquals(99.0, new HabitacionEstandar(1, 99.0).getPrecio());
    }

    @Test
    @DisplayName("Facturable: calcularCosto devuelve el precio de una noche")
    void facturable() {
        Facturable f = new HabitacionDeluxe(201, 150);
        assertEquals(150.0, f.calcularCosto());
    }

    @Test
    @DisplayName("Sobrecarga de calcularCostoEstadia y descuento por tipo")
    void costoEstadiaConDescuentos() {
        assertEquals(100 * 3, new HabitacionEstandar(1, 100).calcularCostoEstadia(3), 0.001);
        assertEquals(100 * 5 * 0.95, new HabitacionDeluxe(2, 100).calcularCostoEstadia(5), 0.001);
        assertEquals(100 * 7 * 0.90, new Suite(3, 100).calcularCostoEstadia(7), 0.001);
        assertEquals(100 * 2 * 0.80, new Suite(3, 100).calcularCostoEstadia(2, 0.20), 0.001);
    }

    @Test
    void validaciones() {
        assertThrows(DatosInvalidosException.class, () -> new Suite(0));
        assertThrows(DatosInvalidosException.class, () -> new Suite(1, -5));
        assertThrows(DatosInvalidosException.class, () -> new Suite(1).calcularCostoEstadia(0));
        assertThrows(DatosInvalidosException.class, () -> new Suite(1).calcularCostoEstadia(2, 1.5));
        assertThrows(DatosInvalidosException.class, () -> new Suite(1).setEstado(null));
    }
}
