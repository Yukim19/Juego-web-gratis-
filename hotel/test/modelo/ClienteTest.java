package modelo;

import excepciones.DatosInvalidosException;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

/** PRUEBAS DE UNIDAD: clase Cliente (encapsulación, validación y constructores). */
class ClienteTest {

    @Test
    @DisplayName("Constructor vacío deja valores por defecto")
    void constructorVacio() {
        Cliente c = new Cliente();
        assertEquals(0, c.getId());
        assertEquals("Sin nombre", c.getNombre());
        assertFalse(c.isHospedado());
    }

    @Test
    @DisplayName("Constructor (id, nombre) deja teléfono y correo sin registrar")
    void constructorParcial() {
        Cliente c = new Cliente(5, "Ana Lugo");
        assertEquals(Cliente.NO_REGISTRADO, c.getTelefono());
        assertEquals(Cliente.NO_REGISTRADO, c.getEmail());
    }

    @Test
    @DisplayName("Constructor completo guarda todos los datos")
    void constructorCompleto() {
        Cliente c = new Cliente(1, "Juan Pérez", "787-555-0100", "juan@mail.com");
        assertEquals("Juan Pérez", c.getNombre());
        assertEquals("787-555-0100", c.getTelefono());
        assertEquals("juan@mail.com", c.getEmail());
    }

    @Test
    void nombreVacioEsInvalido() {
        assertThrows(DatosInvalidosException.class, () -> new Cliente(1, "  ", "787-555-0100", "a@b.com"));
    }

    @Test
    void nombreConNumerosEsInvalido() {
        assertThrows(DatosInvalidosException.class, () -> new Cliente(1, "Juan123", "787-555-0100", "a@b.com"));
    }

    @Test
    void telefonoCortoEsInvalido() {
        Cliente c = new Cliente();
        assertThrows(DatosInvalidosException.class, () -> c.setTelefono("123"));
    }

    @Test
    void telefonoConLetrasEsInvalido() {
        Cliente c = new Cliente();
        assertThrows(DatosInvalidosException.class, () -> c.setTelefono("abc-defg"));
    }

    @Test
    void correoSinArrobaEsInvalido() {
        Cliente c = new Cliente();
        assertThrows(DatosInvalidosException.class, () -> c.setEmail("correo.com"));
    }

    @Test
    void idNegativoEsInvalido() {
        assertThrows(DatosInvalidosException.class, () -> new Cliente(-1, "Ana Lugo"));
    }

    @Test
    void setNombreRecortaEspacios() {
        Cliente c = new Cliente();
        c.setNombre("  Luis Mora  ");
        assertEquals("Luis Mora", c.getNombre());
    }
}
