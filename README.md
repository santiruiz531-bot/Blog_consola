# Blog por consola (POO + persistencia JSON)

Sistema de blog que funciona en la consola de Python. Permite ver, buscar, filtrar, crear y validar publicaciones, y guardarlas en un archivo `posts.json` para que no se pierdan al cerrar el programa.

Es la versión del Módulo 6: el sistema modular del Módulo 5 fue refactorizado para usar **clases y objetos** y se le agregó **persistencia con JSON**.

## Qué hace el programa

```
--- MENU DEL BLOG ---
1. Ver todos los posts
2. Buscar por titulo
3. Filtrar por tag
4. Crear nuevo post
5. Validar posts
6. Guardar posts en JSON
7. Salir
```

- **1. Ver todos los posts:** muestra el título, el autor y el estado de cada post.
- **2. Buscar por titulo:** pide una palabra y muestra los posts cuyo título la contiene. Ignora mayúsculas y minúsculas.
- **3. Filtrar por tag:** pide una etiqueta y muestra los posts que la tienen. Ignora mayúsculas y minúsculas.
- **4. Crear nuevo post:** pide título, contenido, tags (separados por coma) y estado, y agrega el post al blog.
- **5. Validar posts:** revisa los datos de cada post e indica cuáles son válidos y cuáles tienen errores.
- **6. Guardar posts en JSON:** escribe todos los posts actuales en `posts.json`.
- **7. Salir:** si hay posts nuevos sin guardar, pregunta si se quieren guardar; luego muestra un mensaje de despedida y termina.

## Cómo ejecutarlo

Requiere Python 3 y no usa librerías externas.

1. Abrí una terminal en la carpeta raíz del proyecto (la que contiene `main.py`).
2. Ejecutá:

```
python main.py
```

## Organización del proyecto

```
blog_consola/
│
├── main.py
├── README.md
├── posts.json
│
└── blog/
    ├── __init__.py
    ├── datos.py
    ├── menu.py
    ├── modelos.py
    ├── operaciones.py
    └── validaciones.py
```

| Archivo | Responsabilidad |
|---|---|
| `main.py` | Punto de entrada. Carga los posts, crea la instancia de `Blog`, muestra el menú y llama a los métodos del blog según la opción elegida. Está protegido con `if __name__ == "__main__":`. |
| `posts.json` | Archivo donde se guardan los posts entre ejecuciones. |
| `blog/__init__.py` | Permite que Python reconozca la carpeta `blog/` como un paquete. |
| `blog/modelos.py` | Clases `Autor`, `Post` y `Blog`, y funciones para reconstruir objetos desde diccionarios. |
| `blog/datos.py` | Persistencia: carga y guarda `posts.json`. También define `estados_post`, `etiquetas_blog` y el autor principal. |
| `blog/menu.py` | Muestra el menú y pide datos al usuario con `input()`. |
| `blog/operaciones.py` | Funciones auxiliares: dar formato a un post para mostrarlo y convertir un texto de tags en una lista. |
| `blog/validaciones.py` | Función `validar_post(post, estados_validos)`: revisa los datos de un post. |

## Clases principales

### `Autor`
Representa a la persona que escribe en el blog.
- **Atributos:** `nombre`, `bio`, `especialidad`, `redes_sociales`.
- **Método:** `a_diccionario()`, que convierte el autor en un diccionario.

### `Post`
Representa una publicación.
- **Atributos:** `id`, `titulo`, `contenido`, `autor`, `tags`, `estado`.
- **Composición:** el atributo `autor` es una **instancia de `Autor`**, no un texto.
- **Método:** `a_diccionario()`, que convierte el post en un diccionario (incluido el autor).

### `Blog`
Centraliza la lógica principal. Guarda una lista de objetos `Post` en el atributo `posts`.
- `obtener_posts()`: devuelve todos los posts.
- `listar_posts()` y `mostrar_posts(lista)`: muestran posts en consola.
- `buscar_por_titulo(termino)`: devuelve los posts cuyo título contiene el término.
- `filtrar_por_tag(tag)`: devuelve los posts que tienen ese tag.
- `crear_post(titulo, contenido, autor, tags, estado)`: crea un `Post` con un id nuevo y lo agrega a la lista.
- `validar_posts()`: valida todos los posts con `validar_post`.

## Cómo funciona la persistencia con JSON

JSON no puede guardar objetos de Python directamente, así que los datos se convierten en cada sentido:

**Guardar (objetos → JSON)**
1. `guardar_posts(lista)` recorre los posts y llama a `post.a_diccionario()` en cada uno.
2. Se obtiene una lista de diccionarios, compatible con JSON.
3. `json.dump` escribe esa lista en `posts.json`.

**Cargar (JSON → objetos)**
1. Al iniciar, `cargar_posts()` lee `posts.json` con `json.load`.
2. Cada diccionario se convierte nuevamente en un objeto con `post_desde_diccionario` (que a su vez usa `autor_desde_diccionario` para crear el `Autor`).
3. El resultado es una lista de objetos `Post` que se le entrega a `Blog`.

**Manejo de errores**
- Si `posts.json` no existe, está vacío o tiene contenido inválido, el programa avisa y arranca con un blog vacío. El archivo se crea al guardar.
- Si un elemento del JSON está incompleto (por ejemplo, falta una clave), se omite con un aviso que explica el problema, y los demás se cargan normalmente.
- Si no se puede convertir o escribir el archivo al guardar, se muestra un mensaje de error y el programa sigue funcionando.
- Al crear un post, el título, el contenido y los tags no pueden estar vacíos, y el estado debe ser uno de `estados_post`.

## Datos de prueba

El `posts.json` incluido tiene los mismos 7 posts de la entrega anterior. Los posts 1 a 4 son correctos, y los posts 5, 6 y 7 tienen errores a propósito para probar la opción de validación:

- **Post 5:** el `contenido` está vacío.
- **Post 6:** los `tags` son un texto y no una lista.
- **Post 7:** el estado `"pendiente"` no está en `estados_post`.

## Qué cambió respecto al checkpoint anterior (Módulo 5)

| Antes (Módulo 5) | Ahora (Módulo 6) |
|---|---|
| Los posts y el autor eran diccionarios. | Son objetos de las clases `Post` y `Autor`. |
| Las funciones de listar, buscar y filtrar estaban sueltas en `operaciones.py`. | Son métodos de la clase `Blog` en `modelos.py`. |
| Los datos vivían en una lista dentro de `datos.py`. | Se cargan y guardan en `posts.json`, y `datos.py` se encarga de la persistencia. |
| No se podían crear posts. | Hay una opción para crear posts y otra para guardarlos. |
| `validar_post` revisaba diccionarios. | `validar_post` revisa objetos `Post`. |
| Menú de 5 opciones. | Menú de 7 opciones. |

## Autor

Santiago Ruiz - Preentrega 6, Módulo 6.
