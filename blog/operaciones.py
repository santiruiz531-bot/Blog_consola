# Funciones para mostrar, buscar y filtrar publicaciones del blog.

def obtener_nombre_autor(post):
    # Retorna el nombre del autor del post, o un aviso si falta o es incorrecto.
    autor = post.get("autor")
    if type(autor) == dict and autor.get("nombre"):
        return autor["nombre"]
    return "Autor desconocido"


def listar_posts(lista):
    # Recibe una lista de posts y muestra el título y el autor de cada uno.
    for post in lista:
        if type(post) == dict:
            titulo = post.get("titulo")
            if not titulo:
                titulo = "(sin titulo)"
            estado = post.get("estado", "(sin estado)")
            print(f"- {titulo} | Autor: {obtener_nombre_autor(post)} | Estado: {estado}")
        else:
            print("- (elemento invalido, no es un post)")


def buscar_por_titulo(lista, termino):
    # Retorna los posts cuyo título contiene el término (ignora mayúsculas y minúsculas).
    termino = termino.lower()
    resultados = []
    for post in lista:
        if type(post) == dict:
            titulo = post.get("titulo")
            if type(titulo) == str and termino in titulo.lower():
                resultados.append(post)
    return resultados


def filtrar_por_tag(lista, tag):
    # Retorna los posts que tienen el tag indicado (ignora mayúsculas y minúsculas).
    tag_buscado = tag.lower()
    resultados = []
    for post in lista:
        if type(post) == dict:
            tags = post.get("tags")
            # Solo se revisan los tags si realmente son una lista
            if type(tags) == list:
                tiene_tag = False
                for t in tags:
                    if type(t) == str and t.lower() == tag_buscado:
                        tiene_tag = True
                if tiene_tag:
                    resultados.append(post)
    return resultados
