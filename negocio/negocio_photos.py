"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url


def _respuesta_exitosa(respuesta: requests.Response) -> bool:
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def _resumir_url(url: str, largo_maximo: int = 45) -> str:
    """Abrevia una URL extensa para que la tabla general sea legible."""
    if len(url) <= largo_maximo:
        return url
    return url[:largo_maximo - 3] + "..."


def get_photos(tabla: PrettyTable) -> PrettyTable:
    """Carga como máximo 20 fotos y devuelve la tabla recibida."""
    try:
        respuesta = requests.get(photos_url, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return tabla

    if not _respuesta_exitosa(respuesta):
        print(f"No se pudieron obtener las fotos (HTTP {respuesta.status_code}).")
        return tabla
    if not respuesta.content:
        print("La API no devolvió fotos.")
        return tabla

    try:
        fotos = respuesta.json()
    except ValueError:
        print("La API devolvió una respuesta no válida.")
        return tabla

    if not fotos:
        print("La API no devolvió fotos.")
        return tabla

    tabla.field_names = ["Id", "Id Álbum", "Título", "URL", "Miniatura"]
    tabla.max_width = {
        "Id": 10,
        "Id Álbum": 12,
        "Título": 40,
        "URL": 45,
        "Miniatura": 45,
    }
    for foto in fotos[:20]:
        tabla.add_row([
            foto["id"],
            foto["albumId"],
            foto["title"],
            _resumir_url(foto["url"]),
            _resumir_url(foto["thumbnailUrl"]),
        ])

    print(f"Se muestran {len(tabla.rows)} de {len(fotos)} fotos.")
    return tabla


def get_photo_by_id(photo_id: int) -> dict | None:
    """Obtiene una foto por su ID o devuelve None si falla."""
    try:
        respuesta = requests.get(f"{photos_url}/{photo_id}", timeout=10)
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
        print(f"La API no devolvió la foto {photo_id}.")
    else:
        print(f"No se pudo obtener la foto {photo_id} (HTTP {respuesta.status_code}).")
    return None


def post_photos(
    album_id: int, title: str, url: str, thumbnail_url: str
) -> None:
    """Crea una foto asociada al álbum indicado."""
    foto = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    try:
        respuesta = requests.post(photos_url, json=foto, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Foto creada con éxito (simulada; no queda guardada):")
        if respuesta.content:
            print(f"Info de la foto: {respuesta.text}")
    else:
        print(f"No se pudo crear la foto (HTTP {respuesta.status_code}).")


def update_photo(
    photo_id: int, album_id: int, title: str, url: str, thumbnail_url: str
) -> None:
    """Actualiza los datos de una foto existente."""
    foto = {
        "albumId": album_id,
        "title": title,
        "url": url,
        "thumbnailUrl": thumbnail_url,
    }
    try:
        respuesta = requests.put(
            f"{photos_url}/{photo_id}", json=foto, timeout=10
        )
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Foto actualizada con éxito (simulada; no queda guardada):")
        if respuesta.content:
            print(f"Info de la foto: {respuesta.text}")
    else:
        print(f"No se pudo actualizar la foto (HTTP {respuesta.status_code}).")


def delete_photo(photo_id: int) -> None:
    """Elimina la foto indicada por su ID."""
    try:
        respuesta = requests.delete(f"{photos_url}/{photo_id}", timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print(f"Foto {photo_id} eliminada con éxito (simulada; no queda guardada).")
    else:
        print(f"No se pudo eliminar la foto (HTTP {respuesta.status_code}).")
