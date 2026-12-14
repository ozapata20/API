"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares.entradas import solicitar_entero, solicitar_texto
from negocio import (
    delete_album,
    get_album_by_id,
    get_albums,
    post_albums,
    update_album,
)


def _solicitar_id_album() -> int:
    """Solicita un ID de álbum válido."""
    return solicitar_entero("Ingrese ID del álbum [1-100]: ", 1, 100)


def obtener_albums() -> None:
    """Consulta y muestra los álbumes en una tabla."""
    tabla = get_albums(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla.rows:
        print(tabla)


def obtener_album_por_id() -> None:
    """Solicita un ID y muestra el álbum correspondiente."""
    album = get_album_by_id(_solicitar_id_album())
    if album is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ["Id", "Id Usuario", "Título"]
    tabla.add_row([album["id"], album["userId"], album["title"]])
    print(tabla)


def crear_album() -> None:
    """Solicita los datos requeridos y crea un álbum."""
    user_id = solicitar_entero("Ingrese ID de usuario [1-10]: ", 1, 10)
    title = solicitar_texto("Título: ", 200)
    post_albums(user_id, title)


def actualizar_album() -> None:
    """Solicita los datos de un álbum y actualiza sus campos."""
    album_id = _solicitar_id_album()
    user_id = solicitar_entero("Ingrese ID de usuario [1-10]: ", 1, 10)
    title = solicitar_texto("Nuevo título: ", 200)
    update_album(album_id, user_id, title)


def eliminar_album() -> None:
    """Solicita el ID de un álbum y lo elimina."""
    delete_album(_solicitar_id_album())
