"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import HRuleStyle, PrettyTable

from auxiliares.entradas import solicitar_email, solicitar_entero, solicitar_texto
from negocio import (
    delete_user,
    get_user_by_id,
    get_users,
    post_users,
    update_user,
)


def _solicitar_id_user() -> int:
    """Solicita un ID de usuario válido."""
    return solicitar_entero("Ingrese ID del usuario [1-10]: ", 1, 10)


def _solicitar_datos_usuario() -> tuple[
    str,
    str,
    str,
    dict[str, str | dict[str, str]],
    str,
    str,
    dict[str, str],
]:
    """Solicita los campos de usuario, dirección y empresa."""
    name = solicitar_texto("Nombre: ", 100)
    username = solicitar_texto("Nombre de usuario: ", 100)
    email = solicitar_email("Email: ")

    address = {
        "street": solicitar_texto("Calle: ", 100),
        "suite": solicitar_texto("Suite: ", 100),
        "city": solicitar_texto("Ciudad: ", 100),
        "zipcode": solicitar_texto("Código postal: ", 20),
        "geo": {
            "lat": solicitar_texto("Latitud: ", 30),
            "lng": solicitar_texto("Longitud: ", 30),
        },
    }
    phone = solicitar_texto("Teléfono: ", 50)
    website = solicitar_texto("Sitio web: ", 100)
    company = {
        "name": solicitar_texto("Empresa: ", 100),
        "catchPhrase": solicitar_texto("Frase de la empresa: ", 150),
        "bs": solicitar_texto("Descripción de la empresa: ", 150),
    }
    return name, username, email, address, phone, website, company


def obtener_users() -> None:
    """Consulta y muestra los usuarios en una tabla resumida."""
    tabla = get_users(PrettyTable(hrules=HRuleStyle.ALL))
    if tabla.rows:
        print(tabla)


def obtener_user_por_id() -> None:
    """Solicita un ID y muestra el detalle completo del usuario."""
    usuario = get_user_by_id(_solicitar_id_user())
    if usuario is None:
        return

    address = usuario["address"]
    company = usuario["company"]
    campos = [
        ("Id", usuario["id"]),
        ("Nombre", usuario["name"]),
        ("Usuario", usuario["username"]),
        ("Email", usuario["email"]),
        ("Teléfono", usuario["phone"]),
        ("Sitio web", usuario["website"]),
        ("Calle", address["street"]),
        ("Suite", address["suite"]),
        ("Ciudad", address["city"]),
        ("Código postal", address["zipcode"]),
        ("Latitud", address["geo"]["lat"]),
        ("Longitud", address["geo"]["lng"]),
        ("Empresa", company["name"]),
        ("Frase de la empresa", company["catchPhrase"]),
        ("Descripción de la empresa", company["bs"]),
    ]
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ["Campo", "Valor"]
    tabla.max_width = {"Campo": 30, "Valor": 80}
    for campo, valor in campos:
        tabla.add_row([campo, valor])
    print(tabla)


def crear_user() -> None:
    """Solicita los datos requeridos y crea un usuario."""
    datos = _solicitar_datos_usuario()
    post_users(*datos)


def actualizar_user() -> None:
    """Solicita los datos de un usuario y actualiza sus campos."""
    user_id = _solicitar_id_user()
    datos = _solicitar_datos_usuario()
    update_user(user_id, *datos)


def eliminar_user() -> None:
    """Solicita el ID de un usuario y lo elimina."""
    delete_user(_solicitar_id_user())
