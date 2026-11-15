# Datos del autor, estados, etiquetas y publicaciones del blog.

# Diccionario con el perfil del autor 
perfil_autor = {
    "nombre": "Santiago Ruiz",
    "bio": "Apasionado del deporte y la tecnologia, creador de contenido.",
    "especialidad": "Python y tecnologia",
    "redes_sociales": ["@Santiago", "https://miweb.com"]
}

# Tupla con los estados posibles de un post
estados_post = ("borrador", "publicado", "archivado")

# Set de etiquetas del blog 
etiquetas_blog = {"Python", "Programacion", "Desarrollo", "Backend", "Web", "Python"}

# Lista de posts: los posts 1 a 4 son correctos y los posts 5, 6 y 7
# tienen datos incompletos o incorrectos para probar la validación
posts = [
    {
        "id": 1,
        "titulo": "Aprende Python desde 0",
        "contenido": "En este post veremos como empezar a programar con Python.",
        "autor": perfil_autor,
        "tags": ["Python", "Programacion", "Desarrollo"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Recetas de cocina faciles",
        "contenido": "Recetas rapidas y sencillas para cocinar todos los dias.",
        "autor": perfil_autor,
        "tags": ["Cocina", "Recetas", "Faciles"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "11 historico de Boca Juniors",
        "contenido": "Repasamos el once ideal de la historia de Boca Juniors.",
        "autor": perfil_autor,
        "tags": ["Deporte", "Boca", "Historia"],
        "estado": "archivado"
    },
    {
        "id": 4,
        "titulo": "Organizando datos con listas y diccionarios",
        "contenido": "Las listas y los diccionarios permiten organizar la informacion.",
        "autor": perfil_autor,
        "tags": ["Python", "Listas", "Diccionarios"],
        "estado": "publicado"
    },
    {
        # Post incorrecto: falta la clave "contenido"
        "id": 5,
        "titulo": "Mi primer post sin contenido",
        "autor": perfil_autor,
        "tags": ["Python"],
        "estado": "borrador"
    },
    {
        # Post incorrecto: "tags" es un texto en lugar de una lista
        "id": 6,
        "titulo": "Guia rapida de Django",
        "contenido": "Django es un framework web creado con Python.",
        "autor": perfil_autor,
        "tags": "Django",
        "estado": "publicado"
    },
    {
        # Post incorrecto: el estado "pendiente" no está en estados_post
        "id": 7,
        "titulo": "Introduccion a Git",
        "contenido": "Git permite guardar el historial de cambios de un proyecto.",
        "autor": perfil_autor,
        "tags": ["Git", "Herramientas"],
        "estado": "pendiente"
    }
]
