import os

menu = {
    1: "Agregar tarea",
    2: "Ver tareas",
    3: "Marcar tarea como completada",
    4: "Eliminar tarea",
    5: "Salir"
}

tareas = [] 

def guardar_tareas_en_archivo():
    for tarea in tareas:
        estado = "Completada" if tarea["completada"] else "Pendiente"
        linea = f'{tarea["descripcion"]} - {estado}'
        os.system(f'echo "{linea}" >> tareas.txt')
    print("Tareas guardadas en archivo (modo append).")

def agregar_tarea():
    descripcion = input("Ingrese la nueva tarea: ").strip()
    if descripcion != "":
        tarea = {"descripcion": descripcion, "completada": False}
        tareas.append(tarea)
        print(f"Tarea '{descripcion}' añadida.")
    else:
        print("La tarea no puede estar vacía.")

def ver_tareas():
    if not tareas:
        print("No hay tareas registradas.")
    else:
        print("\nLista de tareas:")
        for i, tarea in enumerate(tareas, start=1):
            estado = "Completada" if tarea["completada"] else "Pendiente"
            print(f"{i}. {tarea['descripcion']} [{estado}]")

def marcar_completada():
    ver_tareas()
    if tareas:
        numero = input("Ingrese el número de la tarea a marcar como completada: ").strip()
        if numero.isdigit():
            indice = int(numero) - 1
            if 0 <= indice < len(tareas):
                tareas[indice]["completada"] = True
                print(f"Tarea '{tareas[indice]['descripcion']}' marcada como completada.")
            else:
                print("Número fuera de rango.")
        else:
            print("Entrada inválida, debe ser un número.")

def eliminar_tarea():
    ver_tareas()
    if tareas:
        numero = input("Ingrese el número de la tarea a eliminar: ").strip()
        if numero.isdigit():
            indice = int(numero) - 1
            if 0 <= indice < len(tareas):
                eliminada = tareas.pop(indice)
                print(f"Tarea '{eliminada['descripcion']}' eliminada.")
            else:
                print("Número fuera de rango.")
        else:
            print("Entrada inválida, debe ser un número.")

def mostrar_menu():
    print("\n--- Gestor de Tareas ---")
    for opcion in menu:
        print(f"{opcion}. {menu[opcion]}")

def menu_principal():
    while True:
        mostrar_menu()
        eleccion = input("Seleccione una opción: ").strip()
        if eleccion == "1":
            agregar_tarea()
        elif eleccion == "2":
            ver_tareas()
        elif eleccion == "3":
            marcar_completada()
        elif eleccion == "4":
            eliminar_tarea()
        elif eleccion == "5":
            guardar_tareas_en_archivo()
            print("Gracias por usar el gestor de tareas.")
            break
        else:
            print("Opción no válida, intente de nuevo.")

menu_principal()
