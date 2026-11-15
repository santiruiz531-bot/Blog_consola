# Blog por consola (versión modular)

Sistema de blog que funciona en la consola de Python. Permite ver, buscar, filtrar y validar publicaciones guardadas en memoria. Es la versión del Módulo 5 de un sistema que venía en un único archivo, y ahora está organizada en módulos y en un paquete (`blog/`).

## Qué hace el programa

Muestra un menú interactivo con estas opciones:

```
--- MENU DEL BLOG ---
1. Ver todos los posts
2. Buscar por titulo
3. Filtrar por tag
4. Validar posts
5. Salir
```

- **1. Ver todos los posts:** muestra el título, el autor y el estado de cada post.
- **2. Buscar por titulo:** pide una palabra y muestra los posts cuyo título la contiene. Ignora mayúsculas y minúsculas.
- **3. Filtrar por tag:** pide una etiqueta y muestra los posts que la tienen. Ignora mayúsculas y minúsculas.
- **4. Validar posts:** revisa la estructura de cada post e indica cuáles son válidos y cuáles tienen errores.
- **5. Salir:** muestra un mensaje de despedida y termina el programa.

El programa no se cierra si el usuario escribe texto en lugar de un número, elige una opción inexistente o deja una búsqueda vacía.

## Cómo ejecutarlo

Requiere Python 3 y no usa librerías externas.

1. Abrí una terminal en la carpeta raíz del proyecto (la que contiene `main.py`).
2. Ejecutá:

```
python main.py
```

El archivo que se ejecuta es siempre `main.py`.

## Organización del proyecto

```
blog_consola/
│
├── main.py
├── README.md
│
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── operaciones.py
    └── validaciones.py
```

## Responsabilidad de cada archivo

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Archivo principal. Importa las funciones del paquete `blog`, muestra el menú en un bucle y llama a la función correspondiente según la opción elegida. Su ejecución está protegida con `if __name__ == "__main__":`. |
| `blog/__init__.py` | Permite que Python reconozca la carpeta `blog/` como un paquete. |
| `blog/datos.py` | Estructuras de datos base: `perfil_autor` (diccionario), `estados_post` (tupla), `etiquetas_blog` (set) y `posts` (lista de diccionarios). |
| `blog/menu.py` | Función `mostrar_menu()`: muestra las opciones, captura la opción con `input()` y la retorna. Usa `try-except` para manejar texto en lugar de números. |
| `blog/operaciones.py` | Funciones del blog: `listar_posts(lista)`, `buscar_por_titulo(lista, termino)`, `filtrar_por_tag(lista, tag)` y la función auxiliar `obtener_nombre_autor(post)`. |
| `blog/validaciones.py` | Función `validar_post(post)`: comprueba que el post sea un diccionario, que tenga las claves obligatorias, que título y contenido no estén vacíos, que el autor sea un diccionario con nombre, que los tags sean una lista y que el estado sea válido. |

## Datos de prueba

La lista `posts` tiene 7 publicaciones. Los posts 1 a 4 son correctos, y los posts 5, 6 y 7 tienen errores a propósito para probar la opción de validación:

- **Post 5:** falta la clave `"contenido"`.
- **Post 6:** los `tags` son un texto y no una lista.
- **Post 7:** el estado `"pendiente"` no está en `estados_post`.

En todos los posts, la clave `"autor"` usa el diccionario `perfil_autor`.

## Autor

Santiago Ruiz - Preentrega 5, Módulo 5.