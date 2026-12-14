# Proyecto: API JSONPlaceholder

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API pública de prueba. Permite practicar solicitudes HTTP con distintos grupos de datos.

> **Estado del proyecto:** los grupos `posts`, `comments`, `albums`, `photos`, `todos` y `users` cuentan con operaciones CRUD implementadas.

---

## Ejecutar la aplicación

Se requiere Python y las dependencias `requests` y `prettytable`. Si no están instaladas en el intérprete seleccionado, instalar con:

```bash
python -m pip install requests prettytable
```

Iniciar la aplicación desde la carpeta del proyecto:

```bash
python main.py
```

El menú principal permite seleccionar uno de estos grupos y salir con la opción `0`:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`

Cada grupo ofrece GET de todos los registros, GET por ID, POST, PUT, DELETE y una opción para volver al menú principal.

<div style="page-break-after: always;"></div>

---

## Operaciones disponibles: `posts`

Al seleccionar `posts`, se muestran las operaciones:

| Opción | Método HTTP | Operación |
| --- | --- | --- |
| 1 | GET | Consulta y muestra todas las publicaciones. |
| 2 | GET | Solicita un ID entre 1 y 100 y muestra esa publicación. |
| 3 | POST | Solicita los datos y crea una publicación de prueba. |
| 4 | PUT | Solicita los datos y actualiza una publicación de prueba. El ID ingresado debe estar entre 1 y 100. |
| 5 | DELETE | Solicita el ID y elimina una publicación de prueba. |
| 6 | — | Sale del submenú. |

El código de referencia está organizado así:

| Archivo | Responsabilidad |
| --- | --- |
| `auxiliares/urls.py` | Define las URLs de los recursos de la API. |
| `auxiliares/menus.py` | Define las opciones numéricas del menú principal. |
| `auxiliares/entradas.py` | Solicita y valida entradas compartidas. |
| `presentación/menu_api.py` | Muestra el menú principal y los submenús de cada recurso. |
| `presentación/presentacion_<recurso>.py` | Solicita datos al usuario y presenta los resultados. |
| `negocio/negocio_<recurso>.py` | Envía las solicitudes HTTP y procesa sus respuestas. |
| `main.py` | Inicia la aplicación. |

### Datos de una publicación

El recurso `posts` usa estos campos:

```json
{
  "userId": 1,
  "title": "Título de la publicación",
  "body": "Contenido de la publicación"
}
```

Al crear una publicación, JSONPlaceholder devuelve además un `id` de ejemplo. Para obtener una publicación por ID, actualizarla o eliminarla se usa la ruta `/posts/{id}`.

### Respuestas HTTP

Una respuesta se considera exitosa si su código pertenece al rango 2xx:

```python
200 <= respuesta.status_code < 300
```

Por ejemplo, GET y PUT suelen responder `200`, mientras que POST suele responder `201`. JSONPlaceholder es una API de demostración: POST, PUT y DELETE devuelven respuestas de ejemplo, pero los cambios no quedan guardados permanentemente.

<div style="page-break-after: always;"></div>

---

## Recursos implementados

Cada grupo ofrece un flujo CRUD completo. Las solicitudes usan las URLs definidas en `auxiliares/urls.py`; las entradas se validan antes de enviarse y cualquier respuesta HTTP 2xx se considera exitosa.

| Grupo | URL | Campos principales |
| --- | --- | --- |
| `comments` | [`/comments`](https://jsonplaceholder.typicode.com/comments) | `postId`, `id`, `name`, `email`, `body` |
| `albums` | [`/albums`](https://jsonplaceholder.typicode.com/albums) | `userId`, `id`, `title` |
| `photos` | [`/photos`](https://jsonplaceholder.typicode.com/photos) | `albumId`, `id`, `title`, `url`, `thumbnailUrl` |
| `todos` | [`/todos`](https://jsonplaceholder.typicode.com/todos) | `userId`, `id`, `title`, `completed` |
| `users` | [`/users`](https://jsonplaceholder.typicode.com/users) | `id`, `name`, `username`, `email`, `address`, `phone`, `website`, `company` |

### Particularidades

- `comments`: valida el correo; la tabla general abrevia el cuerpo y GET por ID lo muestra completo.
- `photos`: GET general muestra como máximo 20 fotos e informa el total. Las URLs extensas se abrevian en esa tabla.
- `todos`: `completed` se solicita como sí/no y se envía como booleano JSON.
- `users`: `address` y `company` se envían como objetos anidados, incluyendo `address.geo`. El listado resume ciudad y empresa; GET por ID muestra sus detalles.
- JSONPlaceholder simula POST, PUT y DELETE: los cambios y los IDs de respuesta no quedan guardados permanentemente.

<div style="page-break-after: always;"></div>

---

## Lista de revisión

Si desea hacer un checklist para revisar que todo esté funcionando OK, puede usar este ejemplo.

- [ ] El grupo se puede seleccionar desde el menú principal.
- [ ] El submenú ofrece GET, POST, PUT y DELETE.
- [ ] GET muestra los campos propios del recurso.
- [ ] GET por ID solicita un ID y muestra solo el objeto correspondiente.
- [ ] POST envía un cuerpo JSON con los campos requeridos.
- [ ] PUT y DELETE usan el ID del recurso en la URL.
- [ ] Los IDs y demás entradas se validan antes de enviar la solicitud.
- [ ] Se acepta cualquier respuesta HTTP 2xx como exitosa.
- [ ] Los errores de la API se informan claramente.
- [ ] Se considera que las modificaciones de JSONPlaceholder son simuladas y no persistentes.

---
