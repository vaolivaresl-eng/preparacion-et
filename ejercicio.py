def mostrar_menu():
    print("=== MENÚ ===")
    print("1. Saludar")
    print("2. Mostrar suma")
    print("3. Salir")


opcion = ""

while opcion != "3":
    mostrar_menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Ingrese su nombre: ")
        print(f"Hola, {nombre}!")

    elif opcion == "2":
        num1 = int(input("Ingrese el primer número: "))
        num2 = int(input("Ingrese el segundo número: "))
        print("La suma es:", num1 + num2)

    elif opcion == "3":
        print("Programa finalizado.")

    else:
        print("Opción no válida.")