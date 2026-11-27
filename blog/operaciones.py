# Operaciones: funciones auxiliares de formato y conversión de texto


def formatear_post(post):
    # Retorna una línea de texto con el título, el autor y el estado del post.
    titulo = post.titulo
    if not titulo:
        titulo = "(sin titulo)"
    return f"- {titulo} | Autor: {post.autor.nombre} | Estado: {post.estado}"


def convertir_tags(texto):
    # Convierte un texto separado por comas ("python, web") en una lista de tags.
    tags = []
    for parte in texto.split(","):
        tag = parte.strip()
        if tag != "":
            tags.append(tag)
    return tags
