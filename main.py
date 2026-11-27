# Archivo principal: coordina el programa (carga datos, crea el Blog y atiende el menú)

from blog.datos import cargar_posts, guardar_posts, crear_autor_principal, estados_post
from blog.menu import mostrar_menu, pedir_datos_post
from blog.modelos import Blog

if __name__ == "__main__":

    # Se cargan los posts desde posts.json y se crea la instancia de Blog
    posts_cargados = cargar_posts()
    blog = Blog(posts_cargados, estados_post)

    # Indica si hay posts nuevos que todavía no se guardaron en el JSON
    hay_cambios = False

    # Bucle principal: el programa sigue activo hasta que el usuario elija "7"
    while True:
        opcion = mostrar_menu()

        # Opción 1: ver todos los posts
        if opcion == 1:
            if len(blog.obtener_posts()) == 0:
                print("Todavía no hay posts cargados.")
            else:
                print("Posts disponibles:")
                blog.listar_posts()
            print()

        # Opción 2: buscar por título
        elif opcion == 2:
            termino = input("Buscar por titulo: ")
            print()
            if termino == "":
                print("La busqueda no puede estar vacia.")
            else:
                resultados = blog.buscar_por_titulo(termino)
                if len(resultados) == 0:
                    print("No se encontraron posts con esa palabra.")
                else:
                    print(f"Posts con '{termino}' en el titulo:")
                    blog.mostrar_posts(resultados)
            print()

        # Opción 3: filtrar por tag
        elif opcion == 3:
            tag = input("Filtrar por tag: ")
            print()
            if tag == "":
                print("El tag no puede estar vacio.")
            else:
                resultados = blog.filtrar_por_tag(tag)
                if len(resultados) == 0:
                    print("No se encontraron posts con ese tag.")
                else:
                    print(f"Posts con el tag {tag}:")
                    blog.mostrar_posts(resultados)
            print()

        # Opción 4: crear un nuevo post
        elif opcion == 4:
            datos_post = pedir_datos_post(estados_post)
            if datos_post is not None:
                titulo, contenido, tags, estado = datos_post
                autor = crear_autor_principal()
                post_nuevo = blog.crear_post(titulo, contenido, autor, tags, estado)
                hay_cambios = True
                print(f"Post creado con id {post_nuevo.id}: {post_nuevo.titulo}")
                print("Recordá guardarlo en el JSON con la opción 6.")
                print()

        # Opción 5: validar todos los posts
        elif opcion == 5:
            print("Validacion de posts:")
            numero = 0
            validos = 0
            con_errores = 0
            for es_valido, mensaje in blog.validar_posts():
                numero += 1
                if es_valido:
                    print(f"Post {numero}: válido")
                    validos += 1
                else:
                    print(f"Post {numero}: error - {mensaje}")
                    con_errores += 1
            print()
            print(f"Resumen: {validos} válidos | {con_errores} con errores")
            print()

        # Opción 6: guardar los posts en posts.json
        elif opcion == 6:
            if guardar_posts(blog.obtener_posts()):
                hay_cambios = False
                print("Posts guardados en posts.json")
            print()

        # Opción 7: salir (si hay cambios sin guardar, se pregunta antes de cerrar)
        elif opcion == 7:
            if hay_cambios:
                respuesta = input("Tenés cambios sin guardar. ¿Guardar antes de salir? (s/n): ").strip().lower()
                if respuesta == "s":
                    if guardar_posts(blog.obtener_posts()):
                        print("Posts guardados en posts.json")
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break

        # Cualquier otro número: opción inexistente
        else:
            print("Opción inválida, intenta de nuevo")
            print()
