# Modelos: clases Autor, Post y Blog, y funciones para reconstruir objetos desde diccionarios

from blog.operaciones import formatear_post
from blog.validaciones import validar_post


class Autor:
    # Representa a la persona que escribe en el blog.
    def __init__(self, nombre, bio, especialidad, redes_sociales):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales

    def a_diccionario(self):
        # Convierte el autor en un diccionario (para guardarlo en JSON).
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }


class Post:
    # Representa una publicación. El autor es un objeto de la clase Autor.
    def __init__(self, id, titulo, contenido, autor, tags, estado):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def a_diccionario(self):
        # Convierte el post en un diccionario (para guardarlo en JSON).
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "tags": self.tags,
            "estado": self.estado
        }


class Blog:
    # Centraliza la lógica principal: guarda la lista de objetos Post y trabaja con ella.
    def __init__(self, posts, estados_validos):
        self.posts = posts
        self.estados_validos = estados_validos

    def obtener_posts(self):
        # Retorna todos los posts cargados.
        return self.posts

    def mostrar_posts(self, lista):
        # Muestra en consola los posts de la lista recibida.
        for post in lista:
            print(formatear_post(post))

    def listar_posts(self):
        # Muestra todos los posts del blog.
        self.mostrar_posts(self.posts)

    def buscar_por_titulo(self, termino):
        # Retorna los posts cuyo título contiene el término (ignora mayúsculas y minúsculas).
        termino = termino.lower()
        resultados = []
        for post in self.posts:
            if type(post.titulo) == str and termino in post.titulo.lower():
                resultados.append(post)
        return resultados

    def filtrar_por_tag(self, tag):
        # Retorna los posts que tienen el tag indicado (ignora mayúsculas y minúsculas).
        tag_buscado = tag.lower()
        resultados = []
        for post in self.posts:
            # Solo se revisan los tags si realmente son una lista
            if type(post.tags) == list:
                tiene_tag = False
                for t in post.tags:
                    if type(t) == str and t.lower() == tag_buscado:
                        tiene_tag = True
                if tiene_tag:
                    resultados.append(post)
        return resultados

    def crear_post(self, titulo, contenido, autor, tags, estado):
        # Crea un objeto Post con un id nuevo, lo agrega al blog y lo retorna.
        nuevo_id = 1
        for post in self.posts:
            if type(post.id) == int and post.id >= nuevo_id:
                nuevo_id = post.id + 1
        post_nuevo = Post(nuevo_id, titulo, contenido, autor, tags, estado)
        self.posts.append(post_nuevo)
        return post_nuevo

    def validar_posts(self):
        # Valida todos los posts. Retorna una lista con (es_valido, mensaje) por cada post.
        resultados = []
        for post in self.posts:
            resultados.append(validar_post(post, self.estados_validos))
        return resultados


def autor_desde_diccionario(datos):
    # Crea un Autor desde un diccionario. Retorna (autor, "") o (None, mensaje de error).
    if type(datos) != dict:
        return None, "el autor no es un diccionario"
    for clave in ("nombre", "bio", "especialidad", "redes_sociales"):
        if clave not in datos:
            return None, f'al autor le falta la clave "{clave}"'
    autor = Autor(datos["nombre"], datos["bio"], datos["especialidad"], datos["redes_sociales"])
    return autor, ""


def post_desde_diccionario(datos):
    # Crea un Post desde un diccionario. Retorna (post, "") o (None, mensaje de error).
    if type(datos) != dict:
        return None, "el elemento no es un diccionario"
    for clave in ("id", "titulo", "contenido", "autor", "tags", "estado"):
        if clave not in datos:
            return None, f'falta la clave "{clave}"'
    autor, mensaje = autor_desde_diccionario(datos["autor"])
    if autor is None:
        return None, mensaje
    post = Post(datos["id"], datos["titulo"], datos["contenido"], autor, datos["tags"], datos["estado"])
    return post, ""
