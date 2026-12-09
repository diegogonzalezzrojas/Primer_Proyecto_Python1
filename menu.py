def mostrar_menu():
    print("\n--- MENU ACADEMICO ---")
    print("1. Calcular el promedio de un estudiante")
    print("2. Verificar si aprobo o reprobo")
    print("3. Mostrar un mensaje de despedida")
    print("4. Salir del programa")


def calcular_promedio():
    nota1 = float(input("Ingrese la nota 1: "))
    nota2 = float(input("Ingrese la nota 2: "))
    nota3 = float(input("Ingrese la nota 3: "))
    promedio = (nota1 + nota2 + nota3) / 3
    print("El promedio es:", round(promedio, 2))
    return promedio


def verificar_estado(promedio):
    if promedio >= 70:
        print("Estado: Aprobado")
    else:
        print("Estado: Reprobado")


def mostrar_despedida():
    print("Gracias por usar el sistema academico.")


promedio_actual = None
opcion = ""

while opcion != "4":
    mostrar_menu()
    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        promedio_actual = calcular_promedio()
    elif opcion == "2":
        if promedio_actual is None:
            promedio_actual = calcular_promedio()
        verificar_estado(promedio_actual)
    elif opcion == "3":
        mostrar_despedida()
    elif opcion == "4":
        print("Saliendo del programa...")
    else:
        print("Opcion no valida, intente de nuevo.")