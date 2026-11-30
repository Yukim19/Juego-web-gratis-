package principal;

import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import persistencia.ArchivoManager;
import servicio.Hotel;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.time.LocalDate;
import java.util.Scanner;

import static org.junit.jupiter.api.Assertions.*;

/**
 * PRUEBAS DE SISTEMA: se ejecuta el programa completo (Menu + Hotel + archivos)
 * escribiendo opciones como lo haría un usuario y revisando lo que se imprime.
 */
class SistemaTest {

    @TempDir
    File carpeta;

    private PrintStream original;
    private ByteArrayOutputStream buffer;

    @BeforeEach
    void capturarSalida() throws Exception {
        original = System.out;
        buffer = new ByteArrayOutputStream();
        System.setOut(new PrintStream(buffer, true, StandardCharsets.UTF_8));
    }

    @AfterEach
    void restaurarSalida() {
        System.setOut(original);
    }

    private String ejecutar(String... lineas) {
        Hotel hotel = new Hotel(new ArchivoManager(carpeta.getPath()));
        hotel.cargarHabitacionesPorDefecto();
        String entrada = String.join("\n", lineas) + "\n";
        new Menu(hotel, new Scanner(entrada)).iniciar();
        return buffer.toString(StandardCharsets.UTF_8);
    }

    @Test
    @DisplayName("Se muestra el menú principal con las 8 opciones")
    void menuPrincipal() {
        String s = ejecutar("8", "n");
        assertTrue(s.contains("SISTEMA DE RESERVACIONES HOTEL"));
        for (String opcion : new String[]{"1. Gestionar Clientes", "2. Gestionar Habitaciones",
                "3. Crear Reservación", "4. Check-in", "5. Check-out", "6. Reportes",
                "7. Guardar Información", "8. Salir"}) {
            assertTrue(s.contains(opcion), opcion);
        }
    }

    @Test
    void opcionInvalidaYTextoNoNumerico() {
        String s = ejecutar("99", "abc", "8", "n");
        assertTrue(s.contains("Opción inválida"));
        assertTrue(s.contains("Debe escribir un número entero"));
    }

    @Test
    void registroDeClienteInvalidoMuestraError() {
        String s = ejecutar("1", "1", "Ana Lugo", "123", "ana@mail.com", "0", "8", "n");
        assertTrue(s.contains("Datos inválidos"));
    }

    @Test
    @DisplayName("Escenario completo de un huésped, de la reserva a la factura")
    void escenarioCompleto() {
        String hoy = LocalDate.now().toString();
        String salida = LocalDate.now().plusDays(3).toString();
        String s = ejecutar(
                "1", "1", "María Rivera Soto", "787-555-1234", "maria@correo.com", "0",
                "2", "2", "301", "0",
                "3", "1", "1", hoy, salida, "301", "1", "0",
                "4", "1000",
                "5", "1000",
                "6", "5", "4", "0",
                "8", "s");
        assertTrue(s.contains("Cliente registrado"));
        assertTrue(s.contains("Categoría: la más exclusiva"));          // polimorfismo en pantalla
        assertTrue(s.contains("Reservación creada"));
        assertTrue(s.contains("Check-in realizado"));
        assertTrue(s.contains("ahora está Ocupada"));
        assertTrue(s.contains("Check-out realizado"));
        assertTrue(s.contains("ahora está Disponible"));
        assertTrue(s.contains("FACTURA"));
        assertTrue(s.contains("Información guardada"));
        assertTrue(new File(carpeta, "clientes.txt").exists());
        assertTrue(new File(carpeta, "reservaciones.txt").exists());
        assertTrue(new File(carpeta, "facturas/factura_1000.txt").exists());
    }

    @Test
    void erroresSeMuestranSinRomperElPrograma() {
        String s = ejecutar(
                "1", "3", "42", "0",              // cliente inexistente
                "5", "777",                       // check-out de reservación inexistente
                "4", "abc", "5",                  // texto no numérico y reservación inexistente
                "8", "n");
        assertTrue(s.contains("No existe un cliente con el número 42"));
        assertTrue(s.contains("No existe la reservación #777"));
        assertTrue(s.contains("¡Gracias por usar el sistema!"));
    }

    @Test
    void finDeEntradaTerminaSinExcepcion() {
        assertDoesNotThrow(() -> ejecutar("1"));
    }

    @Test
    void persistenciaEntreEjecuciones() throws Exception {
        ejecutar("1", "1", "Luis Mora", "787-555-0200", "luis@mail.com", "0", "8", "s");
        Hotel segundo = new Hotel(new ArchivoManager(carpeta.getPath()));
        assertTrue(segundo.cargar());
        assertEquals("Luis Mora", segundo.buscarCliente(1).getNombre());
    }
}
