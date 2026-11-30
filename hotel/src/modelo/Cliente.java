package modelo;

import excepciones.DatosInvalidosException;

/**
 * Representa a un cliente (huésped) del hotel.
 * <p>
 * Aplica ENCAPSULACIÓN (atributos privados, getters/setters con validación)
 * y SOBRECARGA DE CONSTRUCTORES (tres constructores).
 */
public class Cliente {

    /** Valor usado cuando el dato aún no se ha registrado. */
    public static final String NO_REGISTRADO = "No registrado";

    private int id;
    private String nombre;
    private String telefono;
    private String email;
    private boolean hospedado;

    /** Constructor vacío: cliente sin datos. */
    public Cliente() {
        this.id = 0;
        this.nombre = "Sin nombre";
        this.telefono = NO_REGISTRADO;
        this.email = NO_REGISTRADO;
    }

    /** Constructor con número y nombre; teléfono y correo quedan pendientes. */
    public Cliente(int id, String nombre) {
        setId(id);
        setNombre(nombre);
        this.telefono = NO_REGISTRADO;
        this.email = NO_REGISTRADO;
    }

    /** Constructor completo. */
    public Cliente(int id, String nombre, String telefono, String email) {
        setId(id);
        setNombre(nombre);
        setTelefono(telefono);
        setEmail(email);
    }

    public int getId() {
        return id;
    }

    /** @throws DatosInvalidosException si el número es negativo */
    public void setId(int id) {
        if (id < 0) {
            throw new DatosInvalidosException("El número de cliente no puede ser negativo.");
        }
        this.id = id;
    }

    public String getNombre() {
        return nombre;
    }

    /** @throws DatosInvalidosException si el nombre está vacío, es muy corto o tiene símbolos no permitidos */
    public void setNombre(String nombre) {
        if (nombre == null || nombre.trim().length() < 3) {
            throw new DatosInvalidosException("El nombre debe tener al menos 3 caracteres.");
        }
        if (!nombre.trim().matches("[\\p{L}][\\p{L} .'-]*")) {
            throw new DatosInvalidosException("El nombre solo puede contener letras, espacios, punto, guion y apóstrofe.");
        }
        this.nombre = nombre.trim();
    }

    public String getTelefono() {
        return telefono;
    }

    /** @throws DatosInvalidosException si no tiene entre 7 y 15 dígitos */
    public void setTelefono(String telefono) {
        if (telefono == null) {
            throw new DatosInvalidosException("El teléfono no puede ser nulo.");
        }
        String t = telefono.trim();
        if (!t.equals(NO_REGISTRADO)) {
            if (!t.matches("[0-9()+\\- ]+")) {
                throw new DatosInvalidosException("El teléfono solo puede tener dígitos, espacios, +, - y paréntesis.");
            }
            int digitos = t.replaceAll("[^0-9]", "").length();
            if (digitos < 7 || digitos > 15) {
                throw new DatosInvalidosException("El teléfono debe tener entre 7 y 15 dígitos.");
            }
        }
        this.telefono = t;
    }

    public String getEmail() {
        return email;
    }

    /** @throws DatosInvalidosException si no tiene formato usuario@dominio.ext */
    public void setEmail(String email) {
        if (email == null) {
            throw new DatosInvalidosException("El correo no puede ser nulo.");
        }
        String e = email.trim();
        if (!e.equals(NO_REGISTRADO) && !e.matches("[\\w.+-]+@[\\w-]+(\\.[\\w-]+)+")) {
            throw new DatosInvalidosException("El correo electrónico no tiene un formato válido.");
        }
        this.email = e;
    }

    public boolean isHospedado() {
        return hospedado;
    }

    public void setHospedado(boolean hospedado) {
        this.hospedado = hospedado;
    }

    @Override
    public String toString() {
        return String.format("Cliente #%d | %s | Tel: %s | Email: %s%s",
                id, nombre, telefono, email, hospedado ? " | HOSPEDADO" : "");
    }
}
