import java.util.Scanner;

public class BienvenidaHotel {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.println("==========================================");
        System.out.println("   ¡Bienvenido/a al Sistema de Reservas   ");
        System.out.println("              del Hotel!                  ");
        System.out.println("==========================================");

        System.out.print("Por favor, ingresa tu nombre: ");
        String nombre = scanner.nextLine().trim();

        System.out.print("Por favor, ingresa tu edad: ");
        int edad = 0;

        if (scanner.hasNextInt()) {
            edad = scanner.nextInt();
        } else {
            System.out.println("Dato no válido para la edad. Se registrará como 0.");
            scanner.next(); // Limpiar entrada inválida
        }

        System.out.println("\n¡Gracias, " + nombre + "! Tu registro inicial (" + edad + " años) se ha completado.");
        System.out.println("Ya podemos continuar con la búsqueda de habitaciones disponibles.");

        scanner.close();
    }
}