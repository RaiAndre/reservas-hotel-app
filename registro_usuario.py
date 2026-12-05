def registrar_huesped():
    print("=" * 42)
    print("       REGISTRO DE HUÉSPED - HOTEL")
    print("=" * 42)

    while True:
        nombre = input("Nombre: ").strip()
        if nombre:
            break
        print("El nombre no puede estar vacío.")

    while True:
        apellido = input("Apellido: ").strip()
        if apellido:
            break
        print("El apellido no puede estar vacío.")

    while True:
        cedula = input("Cédula: ").strip()
        if cedula:
            break
        print("La cédula no puede estar vacía.")

    while True:
        entrada_edad = input("Edad: ").strip()
        if entrada_edad.isdigit():
            edad = int(entrada_edad)
            if 1 <= edad <= 120:
                break
        print("Ingresa una edad válida (número entero entre 1 y 120).")

    while True:
        correo = input("Correo electrónico: ").strip()
        if "@" in correo and "." in correo.split("@")[-1]:
            break
        print("Ingresa un correo válido (ejemplo: usuario@correo.com).")

    huesped = {
        "nombre": nombre,
        "apellido": apellido,
        "cedula": cedula,
        "edad": edad,
        "correo": correo,
    }

    print("\n" + "=" * 42)
    print("        RESUMEN DE REGISTRO EXITOSO")
    print("=" * 42)
    print(f"Nombre completo : {huesped['nombre']} {huesped['apellido']}")
    print(f"Cédula          : {huesped['cedula']}")
    print(f"Edad            : {huesped['edad']} años")
    print(f"Correo          : {huesped['correo']}")
    print("=" * 42)

    return huesped


if __name__ == "__main__":
    registrar_huesped()