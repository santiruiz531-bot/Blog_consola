# Validación de la estructura y los datos de una publicación.

from blog.datos import estados_post


def validar_post(post):
    # Valida la estructura de un post.
    # Retorna (True, "") si es correcto, o (False, mensaje) explicando el error.

    # 1. El post debe ser un diccionario
    if type(post) != dict:
        return False, "el post no es un diccionario"

    # 2. Deben existir las claves obligatorias
    claves_obligatorias = ("id", "titulo", "contenido", "autor", "tags", "estado")
    for clave in claves_obligatorias:
        if clave not in post:
            return False, f'falta la clave "{clave}"'

    # 3. El título no debe estar vacío
    titulo = post["titulo"]
    if type(titulo) != str or titulo.strip() == "":
        return False, "el titulo esta vacio o no es texto"

    # 4. El contenido no debe estar vacío
    contenido = post["contenido"]
    if type(contenido) != str or contenido.strip() == "":
        return False, "el contenido esta vacio o no es texto"

    # 5. El autor debe ser un diccionario con la clave "nombre"
    autor = post["autor"]
    if type(autor) != dict:
        return False, "el autor no es un diccionario"
    if "nombre" not in autor:
        return False, 'el autor no tiene la clave "nombre"'

    # 6. Los tags deben ser una lista
    if type(post["tags"]) != list:
        return False, "los tags no son una lista"

    # 7. El estado debe ser uno de los definidos en estados_post
    if post["estado"] not in estados_post:
        return False, f'el estado "{post["estado"]}" no es valido'

    # Si pasó todas las reglas, el post es válido
    return True, ""
