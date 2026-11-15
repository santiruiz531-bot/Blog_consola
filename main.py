# Punto de entrada: coordina el menú y las operaciones del programa.

from blog.datos import posts
from blog.menu import mostrar_menu
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.validaciones import validar_post


if __name__ == "__main__":

    # Bucle principal: el programa sigue activo hasta que el usuario elija "5"
    while True:
        opcion = mostrar_menu()

        # Opción 1: ver todos los posts
        if opcion == 1:
            print("Posts disponibles:")
            listar_posts(posts)
            print()

        # Opción 2: buscar por título
        elif opcion == 2:
            termino = input("Buscar por titulo: ")
            print()
            if termino == "":
                print("La busqueda no puede estar vacia.")
                print()
            else:
                resultados = buscar_por_titulo(posts, termino)
                if len(resultados) == 0:
                    print("No se encontraron posts con esa palabra.")
                else:
                    print(f"Posts con '{termino}' en el titulo:")
                    listar_posts(resultados)
                print()

        # Opción 3: filtrar por tag
        elif opcion == 3:
            tag = input("Filtrar por tag: ")
            print()
            if tag == "":
                print("El tag no puede estar vacio.")
                print()
            else:
                resultados = filtrar_por_tag(posts, tag)
                if len(resultados) == 0:
                    print("No se encontraron posts con ese tag.")
                else:
                    print(f"Posts con el tag {tag}:")
                    listar_posts(resultados)
                print()

        # Opción 4: validar todos los posts
        elif opcion == 4:
            print("Validacion de posts:")
            numero = 0
            validos = 0
            con_errores = 0
            for post in posts:
                numero += 1
                es_valido, mensaje = validar_post(post)
                if es_valido:
                    print(f"Post {numero}: válido")
                    validos += 1
                else:
                    print(f"Post {numero}: error - {mensaje}")
                    con_errores += 1
            print()
            print(f"Resumen: {validos} válidos | {con_errores} con errores")
            print()

        # Opción 5: salir (break termina el bucle while)
        elif opcion == 5:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break

        # Cualquier otro número: opción inexistente
        else:
            print("Opción inválida, intenta de nuevo")
            print()
