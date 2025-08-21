def ejercicio1():
    print("\n--- Ejercicio 1: Número mayor ---")
    a = int(input("Ingrese el primer número entero: "))
    b = int(input("Ingrese el segundo número entero: "))
    c = int(input("Ingrese el tercer número entero: "))
    
    mayor = max(a, b, c)
    print(f"El número mayor es: {mayor}")

def ejercicio2():
    print("\n--- Ejercicio 2: Datos personales ---")
    nombre = input("Ingrese su nombre: ")
    edad = int(input("Ingrese su edad: "))
    genero = input("Ingrese su género (M/F): ").upper()
    celular = input("Ingrese su número de celular: ")

    if genero == "M":
        print(f"\nNombre: {nombre}, Edad: {edad}")
    else:
        print(f"\nNombre: {nombre}, Celular: {celular}")

def ejercicio3():
    print("\n--- Ejercicio 3: Tabla de multiplicar ---")
    numero = int(input("Ingrese un número positivo: "))
    if numero > 0:
        print(f"\nTabla de multiplicar del {numero}:")
        for i in range(1, 11):
            print(f"{numero} x {i} = {numero * i}")
    else:
        print("Debe ingresar un número positivo.")

def ejercicio4():
    print("\n--- Ejercicio 4: Tienda de artículos de limpieza ---")
    precios = {
        "Mascarilla clínica": 1000,
        "Guantes clínicos": 1000,
        "Delantal clínico": 2000,
        "Amonio Cuaternario": 3000
    }

    print("\nLista de precios:")
    for producto, precio in precios.items():
        print(f"{producto}: ${precio}")

    cant_mascarillas = int(input("\nIngrese cantidad de Mascarillas clínicas: "))
    cant_guantes = int(input("Ingrese cantidad de Guantes clínicos: "))
    cant_delantal = int(input("Ingrese cantidad de Delantales clínicos: "))
    cant_amonio = int(input("Ingrese cantidad de Amonio Cuaternario: "))

    subtotal = (cant_mascarillas * precios["Mascarilla clínica"] +
                cant_guantes * precios["Guantes clínicos"] +
                cant_delantal * precios["Delantal clínico"] +
                cant_amonio * precios["Amonio Cuaternario"])

    descuento = float(input("\nIngrese porcentaje de descuento (0 si no tiene): "))
    if descuento > 0:
        subtotal -= subtotal * (descuento / 100)

    iva = subtotal * 0.19
    total = subtotal + iva

    print("\n--- Boleta DUOC UC ---")
    print(f"Mascarillas clínicas: {cant_mascarillas} x ${precios['Mascarilla clínica']}")
    print(f"Guantes clínicos: {cant_guantes} x ${precios['Guantes clínicos']}")
    print(f"Delantal clínico: {cant_delantal} x ${precios['Delantal clínico']}")
    print(f"Amonio Cuaternario: {cant_amonio} x ${precios['Amonio Cuaternario']}")
    print(f"\nSubtotal: ${subtotal:.0f}")
    print(f"IVA (19%): ${iva:.0f}")
    print(f"TOTAL A PAGAR: ${total:.0f}")


# --- Programa Principal ---
while True:
    print("\n========= MENÚ DE EJERCICIOS =========")
    print("1. Ingresar tres números y mostrar el mayor")
    print("2. Ingresar datos personales")
    print("3. Tabla de multiplicar")
    print("4. Tienda de artículos de limpieza")
    print("5. Salir")

    opcion = input("Seleccione una opción (1-5): ")

    if opcion == "1":
        ejercicio1()
    elif opcion == "2":
        ejercicio2()
    elif opcion == "3":
        ejercicio3()
    elif opcion == "4":
        ejercicio4()
    elif opcion == "5":
        print("¡Gracias por usar el programa! 👋")
        break
    else:
        print("Opción inválida, intente nuevamente.")
