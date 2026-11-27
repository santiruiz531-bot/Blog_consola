# Menú: muestra las opciones y se encarga de pedir datos al usuario con input()

from blog.operaciones import convertir_tags


def mostrar_menu():
    # Muestra el menú y retorna la opción elegida (número entero).
    # Si el usuario escribe texto en lugar de un número, avisa el error
    # y vuelve a mostrar el menú, sin cerrar el programa.
    while True:
        print("--- MENU DEL BLOG ---")
        print("1. Ver todos los posts")
        print("2. Buscar por titulo")
        print("3. Filtrar por tag")
        print("4. Crear nuevo post")
        print("5. Validar posts")
        print("6. Guardar posts en JSON")
        print("7. Salir")
        try:
            opcion = int(input("Elegí una opción: "))
            print()
            return opcion
        except ValueError:
            print()
            print("Error: tenés que ingresar un número, no texto.")
            print()


def pedir_datos_post(estados_validos):
    # Pide los datos de un post nuevo.
    # Retorna (titulo, contenido, tags, estado), o None si algún dato es incorrecto.
    titulo = input("Título: ").strip()
    contenido = input("Contenido: ").strip()
    tags = convertir_tags(input("Tags (separados por coma): "))
    estado = input(f"Estado ({', '.join(estados_validos)}): ").strip().lower()
    print()

    if titulo == "" or contenido == "" or len(tags) == 0:
        print("Error: el título, el contenido y los tags no pueden estar vacíos.")
        print()
        return None
    if estado not in estados_validos:
        print(f'Error: el estado "{estado}" no es válido.')
        print()
        return None
    return titulo, contenido, tags, estado
