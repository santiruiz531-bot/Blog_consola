# Presentación del menú interactivo y lectura de la opción elegida.

def mostrar_menu():
    # Muestra el menú y retorna la opción elegida (número entero).
    # Si el usuario escribe texto en lugar de un número, avisa el error
    # y vuelve a mostrar el menú, sin cerrar el programa.
    while True:
        print("--- MENU DEL BLOG ---")
        print("1. Ver todos los posts")
        print("2. Buscar por titulo")
        print("3. Filtrar por tag")
        print("4. Validar posts")
        print("5. Salir")
        try:
            opcion = int(input("Elegí una opción: "))
            print()
            return opcion
        except ValueError:
            print()
            print("Error: tenés que ingresar un número, no texto.")
            print()
