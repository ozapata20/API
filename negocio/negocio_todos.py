"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import todos_url


def _respuesta_exitosa(respuesta: requests.Response) -> bool:
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_todos(tabla: PrettyTable) -> PrettyTable:
    """Carga las tareas en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(todos_url, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return tabla

    if not _respuesta_exitosa(respuesta):
        print(f"No se pudieron obtener las tareas (HTTP {respuesta.status_code}).")
        return tabla
    if not respuesta.content:
        print("La API no devolvió tareas.")
        return tabla

    try:
        tareas = respuesta.json()
    except ValueError:
        print("La API devolvió una respuesta no válida.")
        return tabla

    tabla.field_names = ["Id", "Id Usuario", "Título", "Completada"]
    tabla.max_width = {"Id": 10, "Id Usuario": 12, "Título": 60, "Completada": 12}
    for tarea in tareas:
        completada = "Sí" if tarea["completed"] else "No"
        tabla.add_row(
            [tarea["id"], tarea["userId"], tarea["title"], completada]
        )
    return tabla


def get_todo_by_id(todo_id: int) -> dict | None:
    """Obtiene una tarea por su ID o devuelve None si falla."""
    try:
        respuesta = requests.get(f"{todos_url}/{todo_id}", timeout=10)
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
        print(f"La API no devolvió la tarea {todo_id}.")
    else:
        print(f"No se pudo obtener la tarea {todo_id} (HTTP {respuesta.status_code}).")
    return None


def post_todos(user_id: int, title: str, completed: bool) -> None:
    """Crea una tarea asociada al usuario indicado."""
    tarea = {"userId": user_id, "title": title, "completed": completed}
    try:
        respuesta = requests.post(todos_url, json=tarea, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Tarea creada con éxito (simulada; no queda guardada):")
        if respuesta.content:
            print(f"Info de la tarea: {respuesta.text}")
    else:
        print(f"No se pudo crear la tarea (HTTP {respuesta.status_code}).")


def update_todo(
    todo_id: int, user_id: int, title: str, completed: bool
) -> None:
    """Actualiza los datos de una tarea existente."""
    tarea = {"userId": user_id, "title": title, "completed": completed}
    try:
        respuesta = requests.put(
            f"{todos_url}/{todo_id}", json=tarea, timeout=10
        )
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Tarea actualizada con éxito (simulada; no queda guardada):")
        if respuesta.content:
            print(f"Info de la tarea: {respuesta.text}")
    else:
        print(f"No se pudo actualizar la tarea (HTTP {respuesta.status_code}).")


def delete_todo(todo_id: int) -> None:
    """Elimina la tarea indicada por su ID."""
    try:
        respuesta = requests.delete(f"{todos_url}/{todo_id}", timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print(f"Tarea {todo_id} eliminada con éxito (simulada; no queda guardada).")
    else:
        print(f"No se pudo eliminar la tarea (HTTP {respuesta.status_code}).")
