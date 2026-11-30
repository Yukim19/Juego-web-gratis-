package persistencia;

import modelo.*;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;

import java.io.File;
import java.io.FileWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.time.LocalDate;

import static org.junit.jupiter.api.Assertions.*;

/** PRUEBAS DE UNIDAD: lectura y escritura de archivos de texto. */
class ArchivoManagerTest {

    @TempDir
    File carpeta;

    @Test
    void clientesSeGuardanYSeLeen() throws IOException {
        ArchivoManager am = new ArchivoManager(carpeta.getPath());
        Cliente c = new Cliente(7, "Rosa Díaz", "787-555-0101", "rosa@mail.com");
        c.setHospedado(true);
        am.guardarClientes(new Cliente[]{c});

        assertTrue(new File(carpeta, "clientes.txt").exists());
        Cliente[] leidos = am.cargarClientes();
        assertEquals(1, leidos.length);
        assertEquals("Rosa Díaz", leidos[0].getNombre());
        assertTrue(leidos[0].isHospedado());
    }

    @Test
    void habitacionesConservanTipoPrecioYEstado() throws IOException {
        ArchivoManager am = new ArchivoManager(carpeta.getPath());
        Habitacion s = new Suite(301, 275.5);
        s.setEstado(EstadoHabitacion.OCUPADA);
        am.guardarHabitaciones(new Habitacion[]{new HabitacionEstandar(101), new HabitacionDeluxe(201), s});

        Habitacion[] leidas = am.cargarHabitaciones();
        assertEquals(3, leidas.length);
        assertTrue(leidas[2] instanceof Suite);
        assertEquals(275.5, leidas[2].getPrecio());
        assertEquals(EstadoHabitacion.OCUPADA, leidas[2].getEstado());
    }

    @Test
    void archivosInexistentesDevuelvenListasVacias() throws IOException {
        ArchivoManager am = new ArchivoManager(new File(carpeta, "no_existe").getPath());
        assertFalse(am.existenDatos());
        assertEquals(0, am.cargarClientes().length);
        assertEquals(0, am.cargarHabitaciones().length);
    }

    @Test
    void lineaCorruptaLanzaIOExceptionConNumeroDeLinea() throws IOException {
        try (FileWriter fw = new FileWriter(new File(carpeta, "clientes.txt"))) {
            fw.write("1|Ana Lugo|787-555-0100|ana@mail.com|false\n");
            fw.write("esto no es un registro\n");
        }
        IOException e = assertThrows(IOException.class, () -> new ArchivoManager(carpeta.getPath()).cargarClientes());
        assertTrue(e.getMessage().contains("línea 2"));
    }

    @Test
    void reservacionReconectaConClienteYHabitacion() throws IOException {
        ArchivoManager am = new ArchivoManager(carpeta.getPath());
        Cliente c = new Cliente(1, "Ana Lugo", "787-555-0100", "ana@mail.com");
        Habitacion h = new Suite(301);
        Reservacion r = new Reservacion(1000, c, h, LocalDate.of(2026, 3, 1), LocalDate.of(2026, 3, 4));
        r.agregarServicio(ServicioExtra.LAVANDERIA);
        am.guardarReservaciones(new Reservacion[]{r});

        Reservacion[] leidas = am.cargarReservaciones(new Cliente[]{c}, new Habitacion[]{h});
        assertSame(c, leidas[0].getCliente());
        assertSame(h, leidas[0].getHabitacion());
        assertEquals(LocalDate.of(2026, 3, 4), leidas[0].getFechaSalida());
        assertEquals(1, leidas[0].getServicios().size());
    }

    @Test
    void facturaSeGuardaEnTexto() throws IOException {
        File f = new ArchivoManager(carpeta.getPath()).guardarFactura(1000, "TOTAL $100.00");
        assertEquals("TOTAL $100.00", Files.readString(f.toPath()));
    }
}
