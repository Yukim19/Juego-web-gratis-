package principal;

import persistencia.ArchivoManager;
import servicio.Hotel;

import java.io.IOException;
import java.util.Scanner;

/**
 * Punto de entrada del Sistema de Reservaciones del Hotel.
 * <p>
 * Uso: {@code java principal.Main [carpeta_de_datos] [--eco]}
 * (por defecto la carpeta es "datos"; {@code --eco} repite en pantalla lo leído).
 */
public class Main {

    public static void main(String[] args) {
        String carpeta = "datos";
        boolean eco = false;
        for (String a : args) {
            if (a.equals("--eco")) {
                eco = true;
            } else {
                carpeta = a;
            }
        }
        Hotel hotel = new Hotel(new ArchivoManager(carpeta));

        try {
            if (hotel.cargar()) {
                System.out.println("Datos cargados desde " + carpeta + "/");
            } else {
                System.out.println("No hay datos previos: se crea el inventario inicial de habitaciones.");
                hotel.cargarHabitacionesPorDefecto();
            }
        } catch (IOException e) {
            System.out.println("No se pudieron leer los archivos de datos (" + e.getMessage() + ").");
            System.out.println("Se inicia con el inventario inicial.");
            hotel.cargarHabitacionesPorDefecto();
        }

        try (Scanner in = new Scanner(System.in)) {
            new Menu(hotel, in, eco).iniciar();
        }
    }
}
