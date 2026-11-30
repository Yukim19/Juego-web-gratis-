package servicio;

import excepciones.*;
import modelo.*;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import persistencia.ArchivoManager;

import java.io.File;
import java.io.IOException;
import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.*;

/**
 * PRUEBAS DE INTEGRACIÓN: Hotel + modelo + excepciones + persistencia trabajando juntos.
 * La fecha "de hoy" se fija en 2026-03-10 para que las pruebas sean repetibles.
 */
class HotelTest {

    static final LocalDate HOY = LocalDate.of(2026, 3, 10);

    @TempDir
    File carpeta;

    Hotel hotel;
    Cliente ana;

    @BeforeEach
    void preparar() throws Exception {
        hotel = nuevoHotel();
        hotel.cargarHabitacionesPorDefecto();
        ana = hotel.registrarCliente("Ana Lugo", "787-555-0100", "ana@mail.com");
    }

    private Hotel nuevoHotel() {
        return new Hotel(new ArchivoManager(carpeta.getPath())) {
            @Override
            protected LocalDate hoy() {
                return HOY;
            }
        };
    }

    // ------------------------------------------------------------ clientes

    @Test
    void registrarAsignaNumerosConsecutivos() {
        Cliente b = hotel.registrarCliente("Luis Mora", "787-555-0200", "luis@mail.com");
        assertEquals(1, ana.getId());
        assertEquals(2, b.getId());
    }

    @Test
    void buscarClienteInexistenteLanzaExcepcion() {
        assertThrows(ClienteNoEncontradoException.class, () -> hotel.buscarCliente(99));
    }

    @Test
    void modificarCliente() throws Exception {
        hotel.modificarCliente(1, "Ana M. Lugo", "787-555-9999", "nueva@mail.com");
        assertEquals("Ana M. Lugo", hotel.buscarCliente(1).getNombre());
    }

    @Test
    void modificarConDatoInvalidoNoCambiaNada() {
        assertThrows(DatosInvalidosException.class,
                () -> hotel.modificarCliente(1, "Nombre Nuevo", "123", "x@y.com"));
        assertEquals("Ana Lugo", ana.getNombre());
    }

    @Test
    void eliminarCliente() throws Exception {
        hotel.eliminarCliente(1);
        assertEquals(0, hotel.getClientes().length);
        assertThrows(ClienteNoEncontradoException.class, () -> hotel.eliminarCliente(1));
    }

    @Test
    void noSePuedeEliminarClienteConReservacionVigente() throws Exception {
        hotel.crearReservacion(1, 101, HOY, HOY.plusDays(2));
        assertThrows(OperacionInvalidaException.class, () -> hotel.eliminarCliente(1));
    }

    @Test
    void buscarPorNombreIgnoraMayusculas() {
        hotel.registrarCliente("Luis Mora", "787-555-0200", "luis@mail.com");
        assertEquals(1, hotel.buscarClientesPorNombre("LUGO").length);
        assertEquals(2, hotel.buscarClientesPorNombre("").length);
    }

    @Test
    @DisplayName("El arreglo de clientes crece más allá de su capacidad inicial")
    void arregloCreceAutomaticamente() {
        for (int i = 0; i < 25; i++) {
            hotel.registrarCliente("Cliente Numero", "787-555-" + (1000 + i), "c" + i + "@mail.com");
        }
        assertEquals(26, hotel.getClientes().length);
    }

    // -------------------------------------------------------- habitaciones

    @Test
    void inventarioPorDefecto() {
        assertEquals(8, hotel.getHabitaciones().length);
    }

    @Test
    void registrarHabitacionNuevaYDuplicada() throws Exception {
        Habitacion h = hotel.registrarHabitacion("Suite", 303, 0);
        assertEquals(Suite.PRECIO_BASE, h.getPrecio());
        assertThrows(OperacionInvalidaException.class, () -> hotel.registrarHabitacion("deluxe", 303, 100));
    }

    @Test
    void tipoDesconocidoEsInvalido() {
        assertThrows(DatosInvalidosException.class, () -> hotel.registrarHabitacion("presidencial", 900, 0));
    }

    @Test
    void habitacionInexistente() {
        assertThrows(HabitacionNoEncontradaException.class, () -> hotel.buscarHabitacion(999));
    }

    // ------------------------------------------------------- reservaciones

    @Test
    void crearReservacionYConsultarla() throws Exception {
        Reservacion r = hotel.crearReservacion(1, 201, HOY.plusDays(1), HOY.plusDays(4));
        assertEquals(1000, r.getNumero());
        assertSame(r, hotel.buscarReservacion(1000));
    }

    @Test
    @DisplayName("Reservar dos veces la misma habitación en fechas que chocan lanza HabitacionNoDisponibleException")
    void dobleReservaRechazada() throws Exception {
        hotel.crearReservacion(1, 201, HOY, HOY.plusDays(4));
        assertThrows(HabitacionNoDisponibleException.class,
                () -> hotel.crearReservacion(1, 201, HOY.plusDays(2), HOY.plusDays(6)));
    }

    @Test
    void mismoDiaDeSalidaPuedeEntrarOtroHuesped() throws Exception {
        hotel.crearReservacion(1, 201, HOY, HOY.plusDays(4));
        assertDoesNotThrow(() -> hotel.crearReservacion(1, 201, HOY.plusDays(4), HOY.plusDays(6)));
    }

    @Test
    void noSePuedeReservarEnElPasado() {
        assertThrows(OperacionInvalidaException.class,
                () -> hotel.crearReservacion(1, 201, HOY.minusDays(1), HOY.plusDays(1)));
    }

    @Test
    void reservaConClienteOHabitacionInexistente() {
        assertThrows(ClienteNoEncontradoException.class, () -> hotel.crearReservacion(50, 201, HOY, HOY.plusDays(1)));
        assertThrows(HabitacionNoEncontradaException.class, () -> hotel.crearReservacion(1, 777, HOY, HOY.plusDays(1)));
    }

    @Test
    void disponibilidadExcluyeHabitacionesReservadas() throws Exception {
        hotel.crearReservacion(1, 201, HOY, HOY.plusDays(3));
        Habitacion[] libres = hotel.habitacionesDisponibles(HOY, HOY.plusDays(2));
        assertEquals(7, libres.length);
        assertEquals(2, hotel.habitacionesDisponibles(HOY, HOY.plusDays(2), "Suite").length);
    }

    @Test
    void cancelarLiberaLaHabitacion() throws Exception {
        hotel.crearReservacion(1, 201, HOY, HOY.plusDays(3));
        hotel.cancelarReservacion(1000);
        assertEquals(EstadoReservacion.CANCELADA, hotel.buscarReservacion(1000).getEstado());
        assertEquals(8, hotel.habitacionesDisponibles(HOY, HOY.plusDays(2)).length);
    }

    @Test
    void cancelarInexistenteOYaCancelada() throws Exception {
        assertThrows(ReservacionNoEncontradaException.class, () -> hotel.cancelarReservacion(5));
        hotel.crearReservacion(1, 201, HOY, HOY.plusDays(3));
        hotel.cancelarReservacion(1000);
        assertThrows(OperacionInvalidaException.class, () -> hotel.cancelarReservacion(1000));
    }

    // ------------------------------------------------------ check-in / out

    @Test
    @DisplayName("Flujo completo: reservar -> check-in -> check-out")
    void flujoCompleto() throws Exception {
        hotel.crearReservacion(1, 301, HOY, HOY.plusDays(2));
        Habitacion suite = hotel.buscarHabitacion(301);

        hotel.checkIn(1000);
        assertEquals(EstadoHabitacion.OCUPADA, suite.getEstado());
        assertTrue(ana.isHospedado());
        assertEquals(EstadoReservacion.ACTIVA, hotel.buscarReservacion(1000).getEstado());

        Reservacion r = hotel.checkOut(1000);
        assertEquals(EstadoHabitacion.DISPONIBLE, suite.getEstado());
        assertFalse(ana.isHospedado());
        assertEquals(EstadoReservacion.FINALIZADA, r.getEstado());
        assertEquals(500 * 1.115, r.getCostoFinal(), 0.001);
        assertTrue(new File(carpeta, "facturas/factura_1000.txt").exists());
    }

    @Test
    void checkInAntesDeLaFechaRechazado() throws Exception {
        hotel.crearReservacion(1, 301, HOY.plusDays(5), HOY.plusDays(7));
        assertThrows(OperacionInvalidaException.class, () -> hotel.checkIn(1000));
    }

    @Test
    void checkOutSinCheckInRechazado() throws Exception {
        hotel.crearReservacion(1, 301, HOY, HOY.plusDays(2));
        assertThrows(OperacionInvalidaException.class, () -> hotel.checkOut(1000));
    }

    @Test
    void checkInDobleRechazado() throws Exception {
        hotel.crearReservacion(1, 301, HOY, HOY.plusDays(2));
        hotel.checkIn(1000);
        assertThrows(OperacionInvalidaException.class, () -> hotel.checkIn(1000));
    }

    @Test
    void checkInConHabitacionTodaviaOcupadaLanzaNoDisponible() throws Exception {
        hotel.crearReservacion(1, 301, HOY.minusDays(0), HOY.plusDays(1));
        hotel.crearReservacion(1, 301, HOY.plusDays(1), HOY.plusDays(3));
        hotel.checkIn(1000);
        // simula el día siguiente: la segunda reserva intenta entrar sin que haya salido el primero
        Hotel manana = new Hotel(new ArchivoManager(carpeta.getPath())) {
            @Override
            protected LocalDate hoy() {
                return HOY.plusDays(1);
            }
        };
        hotel.guardar();
        manana.cargar();
        assertThrows(HabitacionNoDisponibleException.class, () -> manana.checkIn(1001));
    }

    @Test
    void checkOutNoLiberaHospedadoSiTieneOtraEstadiaActiva() throws Exception {
        hotel.crearReservacion(1, 301, HOY, HOY.plusDays(2));
        hotel.crearReservacion(1, 302, HOY, HOY.plusDays(2));
        hotel.checkIn(1000);
        hotel.checkIn(1001);
        hotel.checkOut(1000);
        assertTrue(ana.isHospedado());
        hotel.checkOut(1001);
        assertFalse(ana.isHospedado());
    }

    // ------------------------------------------------------------- reportes

    @Test
    void reportesContienenLosDatos() throws Exception {
        hotel.crearReservacion(1, 201, HOY, HOY.plusDays(2));
        assertTrue(hotel.reporteHabitaciones().contains("Deluxe"));
        assertTrue(hotel.reporteClientes().contains("Ana Lugo"));
        assertTrue(hotel.reporteReservaciones().contains("1000"));
        assertTrue(hotel.reporteOcupacion().contains("0 de 8"));
        hotel.checkIn(1000);
        assertTrue(hotel.reporteOcupacion().contains("1 de 8"));
        hotel.checkOut(1000);
        assertTrue(hotel.reporteIngresos().contains("Deluxe"));
    }

    // ---------------------------------------------------------- persistencia

    @Test
    @DisplayName("Guardar y cargar conserva clientes, habitaciones, reservaciones y contadores")
    void guardarYCargar() throws IOException, Exception {
        hotel.crearReservacion(1, 201, HOY, HOY.plusDays(3), java.util.List.of(ServicioExtra.SPA));
        hotel.checkIn(1000);
        hotel.guardar();

        Hotel otro = nuevoHotel();
        assertTrue(otro.cargar());
        assertEquals(1, otro.getClientes().length);
        assertEquals(8, otro.getHabitaciones().length);
        Reservacion r = otro.buscarReservacion(1000);
        assertEquals(EstadoReservacion.ACTIVA, r.getEstado());
        assertEquals(EstadoHabitacion.OCUPADA, r.getHabitacion().getEstado());
        assertTrue(r.getServicios().contains(ServicioExtra.SPA));
        assertSame(otro.buscarCliente(1), r.getCliente());
        // los contadores continúan sin repetir números
        assertEquals(2, otro.registrarCliente("Luis Mora", "787-555-0200", "l@m.com").getId());
        assertEquals(1001, otro.crearReservacion(2, 301, HOY, HOY.plusDays(1)).getNumero());
    }

    @Test
    void cargarSinArchivosDevuelveFalse() throws Exception {
        File vacia = new File(carpeta, "otra");
        assertFalse(new Hotel(new ArchivoManager(vacia.getPath())).cargar());
    }
}
