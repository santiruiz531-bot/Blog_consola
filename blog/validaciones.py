# Validaciones: reglas lógicas para comprobar que un post (objeto Post) tenga datos correctos


def validar_post(post, estados_validos):
    # Valida los datos de un objeto Post.
    # Retorna (True, "") si es correcto, o (False, mensaje) explicando el error.

    # 1. El título no debe estar vacío
    titulo = post.titulo
    if type(titulo) != str or titulo.strip() == "":
        return False, "el titulo esta vacio o no es texto"

    # 2. El contenido no debe estar vacío
    contenido = post.contenido
    if type(contenido) != str or contenido.strip() == "":
        return False, "el contenido esta vacio o no es texto"

    # 3. El autor debe ser un objeto Autor con nombre
    autor = post.autor
    if not hasattr(autor, "nombre"):
        return False, "el autor no es un objeto Autor"
    if type(autor.nombre) != str or autor.nombre.strip() == "":
        return False, "el autor no tiene nombre"

    # 4. Los tags deben ser una lista
    if type(post.tags) != list:
        return False, "los tags no son una lista"

    # 5. El estado debe ser uno de los estados válidos
    if post.estado not in estados_validos:
        return False, f'el estado "{post.estado}" no es valido'

    # Si pasó todas las reglas, el post es válido
    return True, ""
