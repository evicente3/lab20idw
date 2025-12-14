estudiantes = []

def agregar_estudiante():
    print("\n--- Agregar Estudiante ---")
    nombre = input("Nombre: ")
    try:
        edad = int(input("Edad: "))
        promedio = float(input("Promedio: "))
        estudiante = {
            "nombre": nombre,
            "edad": edad,
            "promedio": promedio
        }
        estudiantes.append(estudiante)
        print("¡Estudiante registrado!")
    except ValueError:
        print("Error: Edad o promedio inválidos.")

def mostrar_estudiantes():
    print("\n--- Lista de Estudiantes ---")
    if not estudiantes:
        print("No hay registros.")
    else:
        for i, est in enumerate(estudiantes, 1):
            print(f"{i}. {est['nombre']} | Edad: {est['edad']} | Prom: {est['promedio']}")

def mejor_promedio():
    print("\n--- Mejor Estudiante ---")
    if not estudiantes:
        print("No hay registros.")
        return
        

    mejor = max(estudiantes, key=lambda x: x['promedio'])
    print(f"El mejor promedio es de {mejor['nombre']} con {mejor['promedio']}")

def buscar_por_nombre():
    print("\n--- Buscar ---")
    busqueda = input("Ingrese nombre a buscar: ").lower()
    encontrado = False
    for est in estudiantes:
        if busqueda in est['nombre'].lower():
            print(f"Encontrado: {est}")
            encontrado = True
    if not encontrado:
        print("No se encontró al estudiante.")

def eliminar_estudiante():
    print("\n--- Eliminar ---")
    nombre_eliminar = input("Ingrese nombre exacto a eliminar: ")
    global estudiantes
    inicial = len(estudiantes)
    estudiantes = [e for e in estudiantes if e['nombre'] != nombre_eliminar]
    
    if len(estudiantes) < inicial:
        print("Estudiante eliminado.")
    else:
        print("No se encontró el nombre exacto.")

def menu():
    while True:
        print("\n=== GESTIÓN ACADÉMICA ===")
        print("1. Agregar estudiante")
        print("2. Mostrar estudiantes")
        print("3. Mostrar mejor promedio")
        print("4. Buscar por nombre")
        print("5. Eliminar por nombre")
        print("6. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1": agregar_estudiante()
        elif opcion == "2": mostrar_estudiantes()
        elif opcion == "3": mejor_promedio()
        elif opcion == "4": buscar_por_nombre()
        elif opcion == "5": eliminar_estudiante()
        elif opcion == "6": 
            print("Saliendo...")
            break
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    menu()