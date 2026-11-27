# Datos: constantes del blog y persistencia (carga y guardado) en el archivo posts.json

import json

from blog.modelos import Autor, post_desde_diccionario

# Nombre del archivo donde se guardan los posts
ARCHIVO_JSON = "posts.json"

# Tupla con los estados posibles de un post
estados_post = ("borrador", "publicado", "archivado")

# Set de etiquetas del blog (el set elimina el "Python" repetido)
etiquetas_blog = {"Python", "Programacion", "Desarrollo", "Backend", "Web", "Python"}


def crear_autor_principal():
    # Retorna el objeto Autor que se usa para los posts nuevos.
    return Autor(
        "Santiago Ruiz",
        "Apasionado del deporte y la tecnologia, creador de contenido.",
        "Python y tecnologia",
        ["@Santiago", "https://miweb.com"]
    )


def cargar_posts():
    # Lee posts.json y retorna una lista de objetos Post.
    # Si el archivo no existe, está vacío o es inválido, retorna una lista vacía.
    posts = []
    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except FileNotFoundError:
        print(f"Aviso: no se encontró {ARCHIVO_JSON}. Se inicia con un blog vacío.")
        return posts
    except json.JSONDecodeError:
        print(f"Aviso: {ARCHIVO_JSON} está vacío o tiene contenido inválido. Se inicia con un blog vacío.")
        return posts
    except OSError:
        print(f"Aviso: no se pudo leer {ARCHIVO_JSON}. Se inicia con un blog vacío.")
        return posts

    # El archivo debe contener una lista de posts
    if type(datos) != list:
        print(f"Aviso: {ARCHIVO_JSON} debe contener una lista de posts. Se inicia con un blog vacío.")
        return posts

    # Cada diccionario se convierte nuevamente en un objeto Post
    numero = 0
    for dato in datos:
        numero += 1
        post, mensaje = post_desde_diccionario(dato)
        if post is None:
            print(f"Aviso: se omitió el elemento {numero} de {ARCHIVO_JSON}: {mensaje}.")
        else:
            posts.append(post)
    return posts


def guardar_posts(lista_posts):
    # Convierte los posts a diccionarios y los guarda en posts.json.
    # Retorna True si se guardó correctamente, o False si hubo un error.
    lista_diccionarios = []
    try:
        for post in lista_posts:
            lista_diccionarios.append(post.a_diccionario())
    except AttributeError:
        print("Error: hay un elemento que no es un Post y no se puede convertir a diccionario.")
        return False

    try:
        with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
            json.dump(lista_diccionarios, archivo, indent=4, ensure_ascii=False)
    except TypeError:
        print("Error: hay datos que no se pueden guardar en formato JSON.")
        return False
    except OSError:
        print(f"Error: no se pudo escribir el archivo {ARCHIVO_JSON}.")
        return False
    return True
