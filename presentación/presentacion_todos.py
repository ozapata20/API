"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares.entradas import (
    solicitar_booleano,
    solicitar_entero,
    solicitar_texto,
)
from negocio import (
    delete_todo,
    get_todo_by_id,
    get_todos,
    post_todos,
    update_todo,
)


def _solicitar_id_todo() -> int:
    """Solicita un ID de tarea válido."""
    return solicitar_entero("Ingrese ID de la tarea [1-200]: ", 1, 200)


def obtener_todos() -> None:
    """Consulta y muestra las tareas en una tabla."""
    tabla = get_todos(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla.rows:
        print(tabla)


def obtener_todo_por_id() -> None:
    """Solicita un ID y muestra la tarea correspondiente."""
    tarea = get_todo_by_id(_solicitar_id_todo())
    if tarea is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ["Id", "Id Usuario", "Título", "Completada"]
    tabla.add_row([
        tarea["id"],
        tarea["userId"],
        tarea["title"],
        "Sí" if tarea["completed"] else "No",
    ])
    print(tabla)


def crear_todo() -> None:
    """Solicita los datos requeridos y crea una tarea."""
    user_id = solicitar_entero("Ingrese ID de usuario [1-10]: ", 1, 10)
    title = solicitar_texto("Título: ", 200)
    completed = solicitar_booleano("¿Está completada?")
    post_todos(user_id, title, completed)


def actualizar_todo() -> None:
    """Solicita los datos de una tarea y actualiza sus campos."""
    todo_id = _solicitar_id_todo()
    user_id = solicitar_entero("Ingrese ID de usuario [1-10]: ", 1, 10)
    title = solicitar_texto("Nuevo título: ", 200)
    completed = solicitar_booleano("¿Está completada?")
    update_todo(todo_id, user_id, title, completed)


def eliminar_todo() -> None:
    """Solicita el ID de una tarea y la elimina."""
    delete_todo(_solicitar_id_todo())
