"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares.entradas import (
    solicitar_email,
    solicitar_entero,
    solicitar_texto,
)
from negocio import (
    delete_comment,
    get_comment_by_id,
    get_comments,
    post_comments,
    update_comment,
)


def _solicitar_id_comment() -> int:
    """Solicita un ID de comentario válido."""
    return solicitar_entero("Ingrese ID del comentario [1-500]: ", 1, 500)


def obtener_comments() -> None:
    """Consulta y muestra los comentarios en una tabla."""
    tabla = get_comments(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla.rows:
        print(tabla)


def obtener_comment_por_id() -> None:
    """Solicita un ID y muestra el comentario completo correspondiente."""
    comentario = get_comment_by_id(_solicitar_id_comment())
    if comentario is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ["Id", "Id Post", "Nombre", "Email", "Comentario"]
    tabla.max_width = {"Id": 10, "Id Post": 10, "Nombre": 30, "Email": 30}
    tabla.add_row([
        comentario["id"],
        comentario["postId"],
        comentario["name"],
        comentario["email"],
        comentario["body"],
    ])
    print(tabla)


def crear_comment() -> None:
    """Solicita los datos requeridos y crea un comentario."""
    post_id = solicitar_entero("Ingrese ID del post [1-100]: ", 1, 100)
    name = solicitar_texto("Nombre: ", 100)
    email = solicitar_email("Email: ")
    body = solicitar_texto("Comentario: ", 2000)
    post_comments(post_id, name, email, body)


def actualizar_comment() -> None:
    """Solicita los datos de un comentario y actualiza sus campos."""
    comment_id = _solicitar_id_comment()
    post_id = solicitar_entero("Ingrese ID del post [1-100]: ", 1, 100)
    name = solicitar_texto("Nuevo nombre: ", 100)
    email = solicitar_email("Nuevo email: ")
    body = solicitar_texto("Nuevo comentario: ", 2000)
    update_comment(comment_id, post_id, name, email, body)


def eliminar_comment() -> None:
    """Solicita el ID de un comentario y lo elimina."""
    delete_comment(_solicitar_id_comment())
