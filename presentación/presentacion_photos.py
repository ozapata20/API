"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares.entradas import (
    solicitar_entero,
    solicitar_texto,
    solicitar_url,
)
from negocio import (
    delete_photo,
    get_photo_by_id,
    get_photos,
    post_photos,
    update_photo,
)


def _solicitar_id_photo() -> int:
    """Solicita un ID de foto válido."""
    return solicitar_entero("Ingrese ID de la foto [1-5000]: ", 1, 5000)


def obtener_photos() -> None:
    """Consulta y muestra hasta 20 fotos en una tabla."""
    tabla = get_photos(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla.rows:
        print(tabla)


def obtener_photo_por_id() -> None:
    """Solicita un ID y muestra la foto correspondiente."""
    foto = get_photo_by_id(_solicitar_id_photo())
    if foto is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ["Id", "Id Álbum", "Título", "URL", "Miniatura"]
    tabla.max_width = {
        "Id": 10,
        "Id Álbum": 12,
        "Título": 40,
        "URL": 60,
        "Miniatura": 60,
    }
    tabla.add_row([
        foto["id"],
        foto["albumId"],
        foto["title"],
        foto["url"],
        foto["thumbnailUrl"],
    ])
    print(tabla)


def crear_photo() -> None:
    """Solicita los datos requeridos y crea una foto."""
    album_id = solicitar_entero("Ingrese ID de álbum [1-100]: ", 1, 100)
    title = solicitar_texto("Título: ", 200)
    url = solicitar_url("URL: ")
    thumbnail_url = solicitar_url("Miniatura URL: ")
    post_photos(album_id, title, url, thumbnail_url)


def actualizar_photo() -> None:
    """Solicita los datos de una foto y actualiza sus campos."""
    photo_id = _solicitar_id_photo()
    album_id = solicitar_entero("Ingrese ID de álbum [1-100]: ", 1, 100)
    title = solicitar_texto("Nuevo título: ", 200)
    url = solicitar_url("Nueva URL: ")
    thumbnail_url = solicitar_url("Nueva miniatura URL: ")
    update_photo(photo_id, album_id, title, url, thumbnail_url)


def eliminar_photo() -> None:
    """Solicita el ID de una foto y la elimina."""
    delete_photo(_solicitar_id_photo())
