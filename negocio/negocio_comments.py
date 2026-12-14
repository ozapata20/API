"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import comments_url


def _respuesta_exitosa(respuesta: requests.Response) -> bool:
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_comments(tabla: PrettyTable) -> PrettyTable:
    """Carga los comentarios en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(comments_url, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return tabla

    if not _respuesta_exitosa(respuesta):
        print(
            "No se pudieron obtener los comentarios "
            f"(HTTP {respuesta.status_code})."
        )
        return tabla
    if not respuesta.content:
        print("La API no devolvió comentarios.")
        return tabla

    try:
        comentarios = respuesta.json()
    except ValueError:
        print("La API devolvió una respuesta no válida.")
        return tabla

    tabla.field_names = ["Id", "Id Post", "Nombre", "Email", "Comentario"]
    tabla.max_width = {
        "Id": 10,
        "Id Post": 10,
        "Nombre": 30,
        "Email": 30,
        "Comentario": 80,
    }
    for comentario in comentarios:
        cuerpo = comentario["body"]
        if len(cuerpo) > 80:
            cuerpo = cuerpo[:77] + "..."
        tabla.add_row([
            comentario["id"],
            comentario["postId"],
            comentario["name"],
            comentario["email"],
            cuerpo,
        ])
    return tabla


def get_comment_by_id(comment_id: int) -> dict | None:
    """Obtiene un comentario por su ID o devuelve None si falla."""
    try:
        respuesta = requests.get(f"{comments_url}/{comment_id}", timeout=10)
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
        print(f"La API no devolvió el comentario {comment_id}.")
    else:
        print(
            f"No se pudo obtener el comentario {comment_id} "
            f"(HTTP {respuesta.status_code})."
        )
    return None


def post_comments(post_id: int, name: str, email: str, body: str) -> None:
    """Crea un comentario asociado a la publicación indicada."""
    comentario = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    try:
        respuesta = requests.post(comments_url, json=comentario, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Comentario creado con éxito (simulado; no queda guardado):")
        if respuesta.content:
            print(f"Info del comentario: {respuesta.text}")
    else:
        print(f"No se pudo crear el comentario (HTTP {respuesta.status_code}).")


def update_comment(
    comment_id: int, post_id: int, name: str, email: str, body: str
) -> None:
    """Actualiza los datos de un comentario existente."""
    comentario = {
        "postId": post_id,
        "name": name,
        "email": email,
        "body": body,
    }
    try:
        respuesta = requests.put(
            f"{comments_url}/{comment_id}", json=comentario, timeout=10
        )
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Comentario actualizado con éxito (simulado; no queda guardado):")
        if respuesta.content:
            print(f"Info del comentario: {respuesta.text}")
    else:
        print(f"No se pudo actualizar el comentario (HTTP {respuesta.status_code}).")


def delete_comment(comment_id: int) -> None:
    """Elimina el comentario indicado por su ID."""
    try:
        respuesta = requests.delete(
            f"{comments_url}/{comment_id}", timeout=10
        )
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print(
            f"Comentario {comment_id} eliminado con éxito "
            "(simulado; no queda guardado)."
        )
    else:
        print(
            f"No se pudo eliminar el comentario (HTTP {respuesta.status_code})."
        )
