package modelo;

import excepciones.DatosInvalidosException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import java.time.LocalDate;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

/** PRUEBAS DE UNIDAD: Reservacion (composición, costos, fechas). */
class ReservacionTest {

    private Cliente cliente;

    @BeforeEach
    void preparar() {
        cliente = new Cliente(1, "Ana Lugo", "787-555-0100", "ana@mail.com");
    }

    @Test
    @DisplayName("Composición: la reservación contiene cliente y habitación")
    void composicion() {
        Habitacion h = new Suite(301);
        Reservacion r = new Reservacion(1000, cliente, h, LocalDate.of(2026, 3, 1), LocalDate.of(2026, 3, 3));
        assertSame(cliente, r.getCliente());
        assertSame(h, r.getHabitacion());
        assertEquals(EstadoReservacion.CONFIRMADA, r.getEstado());
    }

    @Test
    void salidaDebeSerPosteriorAEntrada() {
        Habitacion h = new Suite(301);
        LocalDate d = LocalDate.of(2026, 3, 1);
        assertThrows(DatosInvalidosException.class, () -> new Reservacion(1, cliente, h, d, d));
        assertThrows(DatosInvalidosException.class, () -> new Reservacion(1, cliente, h, d, d.minusDays(1)));
    }

    @Test
    void clienteYHabitacionObligatorios() {
        LocalDate d = LocalDate.of(2026, 3, 1);
        assertThrows(DatosInvalidosException.class, () -> new Reservacion(1, null, new Suite(1), d, d.plusDays(1)));
        assertThrows(DatosInvalidosException.class, () -> new Reservacion(1, cliente, null, d, d.plusDays(1)));
    }

    @Test
    void calculaNoches() {
        Reservacion r = new Reservacion(1, cliente, new HabitacionEstandar(1),
                LocalDate.of(2026, 3, 1), LocalDate.of(2026, 3, 5));
        assertEquals(4, r.getNoches());
    }

    @Test
    @DisplayName("Costo en temporada baja: noches x precio + 11.5% de impuesto")
    void costoTemporadaBaja() {
        Reservacion r = new Reservacion(1, cliente, new HabitacionEstandar(1, 100),
                LocalDate.of(2026, 3, 1), LocalDate.of(2026, 3, 4));
        assertEquals(300.0, r.calcularSubtotal(), 0.001);
        assertEquals(300.0 * 1.115, r.calcularCosto(), 0.001);
    }

    @Test
    @DisplayName("Temporada alta (julio) recarga 20% por noche")
    void costoTemporadaAlta() {
        Reservacion r = new Reservacion(1, cliente, new HabitacionEstandar(1, 100),
                LocalDate.of(2026, 7, 1), LocalDate.of(2026, 7, 3));
        assertEquals(240.0, r.calcularSubtotalHabitacion(), 0.001);
    }

    @Test
    @DisplayName("Estadía que cruza de temporada baja a alta")
    void costoCruzaTemporadas() {
        // 29 y 30 nov (baja) + 1 dic (alta) = 100 + 100 + 120
        Reservacion r = new Reservacion(1, cliente, new HabitacionEstandar(1, 100),
                LocalDate.of(2026, 11, 29), LocalDate.of(2026, 12, 2));
        assertEquals(320.0, r.calcularSubtotalHabitacion(), 0.001);
    }

    @Test
    @DisplayName("Suite de 7 noches recibe 10% de descuento y los servicios suman")
    void descuentoYServicios() {
        Reservacion r = new Reservacion(1, cliente, new Suite(301, 100),
                LocalDate.of(2026, 3, 1), LocalDate.of(2026, 3, 8),
                List.of(ServicioExtra.SPA, ServicioExtra.DESAYUNO));
        assertEquals(70.0, r.calcularDescuento(), 0.001);
        assertEquals(75.0, r.calcularServicios(), 0.001);
        assertEquals(700 - 70 + 75, r.calcularSubtotal(), 0.001);
    }

    @Test
    void servicioDuplicadoSeIgnora() {
        Reservacion r = new Reservacion(1, cliente, new Suite(1),
                LocalDate.of(2026, 3, 1), LocalDate.of(2026, 3, 2));
        r.agregarServicio(ServicioExtra.SPA);
        r.agregarServicio(ServicioExtra.SPA);
        assertEquals(1, r.getServicios().size());
    }

    @Test
    @DisplayName("seSolapaCon: el día de salida queda libre")
    void solapamiento() {
        Reservacion r = new Reservacion(1, cliente, new Suite(1),
                LocalDate.of(2026, 3, 10), LocalDate.of(2026, 3, 15));
        assertTrue(r.seSolapaCon(LocalDate.of(2026, 3, 12), LocalDate.of(2026, 3, 13)));
        assertTrue(r.seSolapaCon(LocalDate.of(2026, 3, 8), LocalDate.of(2026, 3, 11)));
        assertFalse(r.seSolapaCon(LocalDate.of(2026, 3, 15), LocalDate.of(2026, 3, 18)));
        assertFalse(r.seSolapaCon(LocalDate.of(2026, 3, 5), LocalDate.of(2026, 3, 10)));
    }

    @Test
    void facturaContieneTotal() {
        Reservacion r = new Reservacion(1000, cliente, new HabitacionEstandar(1, 100),
                LocalDate.of(2026, 3, 1), LocalDate.of(2026, 3, 3));
        String f = r.generarFactura();
        assertTrue(f.contains("Reservación #1000"));
        assertTrue(f.contains("TOTAL"));
        assertTrue(f.contains(String.format("%.2f", 200 * 1.115)));
    }
}
