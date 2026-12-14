"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import albums_url


def _respuesta_exitosa(respuesta: requests.Response) -> bool:
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_albums(tabla: PrettyTable) -> PrettyTable:
    """Carga los álbumes en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(albums_url, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return tabla

    if not _respuesta_exitosa(respuesta):
        print(f"No se pudieron obtener los álbumes (HTTP {respuesta.status_code}).")
        return tabla
    if not respuesta.content:
        print("La API no devolvió álbumes.")
        return tabla

    try:
        albums = respuesta.json()
    except ValueError:
        print("La API devolvió una respuesta no válida.")
        return tabla

    tabla.field_names = ["Id", "Id Usuario", "Título"]
    tabla.max_width = {"Id": 10, "Id Usuario": 12, "Título": 60}
    for album in albums:
        tabla.add_row([album["id"], album["userId"], album["title"]])
    return tabla


def get_album_by_id(album_id: int) -> dict | None:
    """Obtiene un álbum por su ID o devuelve None si falla."""
    try:
        respuesta = requests.get(f"{albums_url}/{album_id}", timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return None

    if _respuesta_exitosa(respuesta) and respuesta.content:
        try:
            return respuesta.json()
        except ValueError:
            print("La API devolvió una respuesta no válida.")
            return None

    if _respuesta_exitosa(respuesta):
        print(f"La API no devolvió el álbum {album_id}.")
    else:
        print(f"No se pudo obtener el álbum {album_id} (HTTP {respuesta.status_code}).")
    return None


def post_albums(user_id: int, title: str) -> None:
    """Crea un álbum asociado al usuario indicado."""
    album = {"userId": user_id, "title": title}
    try:
        respuesta = requests.post(albums_url, json=album, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Álbum creado con éxito (simulado; no queda guardado):")
        if respuesta.content:
            print(f"Info del álbum: {respuesta.text}")
    else:
        print(f"No se pudo crear el álbum (HTTP {respuesta.status_code}).")


def update_album(album_id: int, user_id: int, title: str) -> None:
    """Actualiza los datos de un álbum existente."""
    album = {"userId": user_id, "title": title}
    try:
        respuesta = requests.put(
            f"{albums_url}/{album_id}", json=album, timeout=10
        )
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Álbum actualizado con éxito (simulado; no queda guardado):")
        if respuesta.content:
            print(f"Info del álbum: {respuesta.text}")
    else:
        print(f"No se pudo actualizar el álbum (HTTP {respuesta.status_code}).")


def delete_album(album_id: int) -> None:
    """Elimina el álbum indicado por su ID."""
    try:
        respuesta = requests.delete(f"{albums_url}/{album_id}", timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print(f"Álbum {album_id} eliminado con éxito (simulado; no queda guardado).")
    else:
        print(f"No se pudo eliminar el álbum (HTTP {respuesta.status_code}).")
