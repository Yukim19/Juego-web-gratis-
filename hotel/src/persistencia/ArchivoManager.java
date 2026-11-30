package persistencia;

import modelo.Cliente;
import modelo.Habitacion;
import modelo.HabitacionDeluxe;
import modelo.HabitacionEstandar;
import modelo.Reservacion;
import modelo.EstadoHabitacion;
import modelo.EstadoReservacion;
import modelo.ServicioExtra;
import modelo.Suite;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.File;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.time.LocalDate;

/**
 * Persistencia básica en archivos de texto plano (clientes.txt, habitaciones.txt,
 * reservaciones.txt) usando FileReader/FileWriter con BufferedReader/BufferedWriter.
 * <p>
 * Formato: un registro por línea, campos separados por el carácter '|'.
 */
public class ArchivoManager {

    private static final String SEP = "|";

    private final File carpeta;

    /** @param carpeta directorio donde viven los .txt (se crea si no existe) */
    public ArchivoManager(String carpeta) {
        this.carpeta = new File(carpeta);
    }

    public File getCarpeta() {
        return carpeta;
    }

    private File archivo(String nombre) {
        return new File(carpeta, nombre);
    }

    /** @return true si existe al menos un archivo de datos previo */
    public boolean existenDatos() {
        return archivo("clientes.txt").exists() || archivo("habitaciones.txt").exists()
                || archivo("reservaciones.txt").exists();
    }

    // ------------------------------------------------------------------ clientes

    public void guardarClientes(Cliente[] clientes) throws IOException {
        asegurarCarpeta();
        try (BufferedWriter bw = new BufferedWriter(new FileWriter(archivo("clientes.txt")))) {
            for (Cliente c : clientes) {
                bw.write(c.getId() + SEP + c.getNombre() + SEP + c.getTelefono() + SEP
                        + c.getEmail() + SEP + c.isHospedado());
                bw.newLine();
            }
        }
    }

    public Cliente[] cargarClientes() throws IOException {
        File f = archivo("clientes.txt");
        if (!f.exists()) {
            return new Cliente[0];
        }
        Cliente[] lista = new Cliente[0];
        try (BufferedReader br = new BufferedReader(new FileReader(f))) {
            String linea;
            int n = 0;
            while ((linea = br.readLine()) != null) {
                n++;
                if (linea.isBlank()) {
                    continue;
                }
                String[] p = linea.split("\\" + SEP, -1);
                try {
                    Cliente c = new Cliente(Integer.parseInt(p[0]), p[1], p[2], p[3]);
                    c.setHospedado(Boolean.parseBoolean(p[4]));
                    lista = java.util.Arrays.copyOf(lista, lista.length + 1);
                    lista[lista.length - 1] = c;
                } catch (RuntimeException e) {
                    throw new IOException("clientes.txt línea " + n + " inválida: " + e.getMessage(), e);
                }
            }
        }
        return lista;
    }

    // --------------------------------------------------------------- habitaciones

    public void guardarHabitaciones(Habitacion[] habitaciones) throws IOException {
        asegurarCarpeta();
        try (BufferedWriter bw = new BufferedWriter(new FileWriter(archivo("habitaciones.txt")))) {
            for (Habitacion h : habitaciones) {
                bw.write(h.getTipo() + SEP + h.getNumero() + SEP + h.getPrecio() + SEP + h.getEstado().name());
                bw.newLine();
            }
        }
    }

    public Habitacion[] cargarHabitaciones() throws IOException {
        File f = archivo("habitaciones.txt");
        if (!f.exists()) {
            return new Habitacion[0];
        }
        Habitacion[] lista = new Habitacion[0];
        try (BufferedReader br = new BufferedReader(new FileReader(f))) {
            String linea;
            int n = 0;
            while ((linea = br.readLine()) != null) {
                n++;
                if (linea.isBlank()) {
                    continue;
                }
                String[] p = linea.split("\\" + SEP, -1);
                try {
                    int numero = Integer.parseInt(p[1]);
                    double precio = Double.parseDouble(p[2]);
                    Habitacion h;
                    switch (p[0]) {
                        case "Estándar":
                            h = new HabitacionEstandar(numero, precio);
                            break;
                        case "Deluxe":
                            h = new HabitacionDeluxe(numero, precio);
                            break;
                        case "Suite":
                            h = new Suite(numero, precio);
                            break;
                        default:
                            throw new IllegalArgumentException("tipo desconocido: " + p[0]);
                    }
                    h.setEstado(EstadoHabitacion.valueOf(p[3]));
                    lista = java.util.Arrays.copyOf(lista, lista.length + 1);
                    lista[lista.length - 1] = h;
                } catch (RuntimeException e) {
                    throw new IOException("habitaciones.txt línea " + n + " inválida: " + e.getMessage(), e);
                }
            }
        }
        return lista;
    }

    // -------------------------------------------------------------- reservaciones

    public void guardarReservaciones(Reservacion[] reservaciones) throws IOException {
        asegurarCarpeta();
        try (BufferedWriter bw = new BufferedWriter(new FileWriter(archivo("reservaciones.txt")))) {
            for (Reservacion r : reservaciones) {
                StringBuilder servicios = new StringBuilder();
                for (ServicioExtra s : r.getServicios()) {
                    if (servicios.length() > 0) {
                        servicios.append(',');
                    }
                    servicios.append(s.name());
                }
                bw.write(r.getNumero() + SEP + r.getCliente().getId() + SEP + r.getHabitacion().getNumero()
                        + SEP + r.getFechaEntrada() + SEP + r.getFechaSalida() + SEP + r.getEstado().name()
                        + SEP + servicios + SEP + r.getCostoFinal());
                bw.newLine();
            }
        }
    }

    /**
     * Carga las reservaciones y reconecta cada una con su cliente y habitación (composición).
     *
     * @param clientes     clientes ya cargados
     * @param habitaciones habitaciones ya cargadas
     */
    public Reservacion[] cargarReservaciones(Cliente[] clientes, Habitacion[] habitaciones) throws IOException {
        File f = archivo("reservaciones.txt");
        if (!f.exists()) {
            return new Reservacion[0];
        }
        Reservacion[] lista = new Reservacion[0];
        try (BufferedReader br = new BufferedReader(new FileReader(f))) {
            String linea;
            int n = 0;
            while ((linea = br.readLine()) != null) {
                n++;
                if (linea.isBlank()) {
                    continue;
                }
                String[] p = linea.split("\\" + SEP, -1);
                try {
                    Cliente c = buscar(clientes, Integer.parseInt(p[1]));
                    Habitacion h = buscar(habitaciones, Integer.parseInt(p[2]));
                    Reservacion r = new Reservacion(Integer.parseInt(p[0]), c, h,
                            LocalDate.parse(p[3]), LocalDate.parse(p[4]));
                    r.setEstado(EstadoReservacion.valueOf(p[5]));
                    if (!p[6].isEmpty()) {
                        for (String s : p[6].split(",")) {
                            r.agregarServicio(ServicioExtra.valueOf(s));
                        }
                    }
                    r.setCostoFinal(Double.parseDouble(p[7]));
                    lista = java.util.Arrays.copyOf(lista, lista.length + 1);
                    lista[lista.length - 1] = r;
                } catch (RuntimeException e) {
                    throw new IOException("reservaciones.txt línea " + n + " inválida: " + e.getMessage(), e);
                }
            }
        }
        return lista;
    }

    private static Cliente buscar(Cliente[] cs, int id) {
        for (Cliente c : cs) {
            if (c.getId() == id) {
                return c;
            }
        }
        throw new IllegalArgumentException("cliente " + id + " no existe");
    }

    private static Habitacion buscar(Habitacion[] hs, int numero) {
        for (Habitacion h : hs) {
            if (h.getNumero() == numero) {
                return h;
            }
        }
        throw new IllegalArgumentException("habitación " + numero + " no existe");
    }

    // ------------------------------------------------------------------- facturas

    /**
     * EXTENSIÓN: guarda una factura como archivo de texto en datos/facturas/.
     *
     * @return el archivo creado
     */
    public File guardarFactura(int numeroReservacion, String texto) throws IOException {
        File dir = new File(carpeta, "facturas");
        if (!dir.exists() && !dir.mkdirs()) {
            throw new IOException("No se pudo crear la carpeta " + dir);
        }
        File f = new File(dir, "factura_" + numeroReservacion + ".txt");
        try (BufferedWriter bw = new BufferedWriter(new FileWriter(f))) {
            bw.write(texto);
        }
        return f;
    }

    private void asegurarCarpeta() throws IOException {
        if (!carpeta.exists() && !carpeta.mkdirs()) {
            throw new IOException("No se pudo crear la carpeta " + carpeta);
        }
    }
}
