"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta: requests.Response) -> bool:
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable) -> PrettyTable:
    """Carga los usuarios en la tabla recibida y la devuelve."""
    try:
        respuesta = requests.get(users_url, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return tabla

    if not _respuesta_exitosa(respuesta):
        print(f"No se pudieron obtener los usuarios (HTTP {respuesta.status_code}).")
        return tabla
    if not respuesta.content:
        print("La API no devolvió usuarios.")
        return tabla

    try:
        usuarios = respuesta.json()
    except ValueError:
        print("La API devolvió una respuesta no válida.")
        return tabla

    tabla.field_names = [
        "Id",
        "Nombre",
        "Usuario",
        "Email",
        "Teléfono",
        "Sitio web",
        "Ciudad",
        "Empresa",
    ]
    tabla.max_width = {
        "Id": 8,
        "Nombre": 24,
        "Usuario": 20,
        "Email": 30,
        "Teléfono": 20,
        "Sitio web": 24,
        "Ciudad": 20,
        "Empresa": 24,
    }
    for usuario in usuarios:
        tabla.add_row([
            usuario["id"],
            usuario["name"],
            usuario["username"],
            usuario["email"],
            usuario["phone"],
            usuario["website"],
            usuario["address"]["city"],
            usuario["company"]["name"],
        ])
    return tabla


def get_user_by_id(user_id: int) -> dict | None:
    """Obtiene un usuario por su ID o devuelve None si falla."""
    try:
        respuesta = requests.get(f"{users_url}/{user_id}", timeout=10)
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
        print(f"La API no devolvió el usuario {user_id}.")
    else:
        print(f"No se pudo obtener el usuario {user_id} (HTTP {respuesta.status_code}).")
    return None


def post_users(
    name: str,
    username: str,
    email: str,
    address: dict[str, str | dict[str, str]],
    phone: str,
    website: str,
    company: dict[str, str],
) -> None:
    """Crea un usuario con dirección y empresa anidadas."""
    usuario = {
        "name": name,
        "username": username,
        "email": email,
        "address": address,
        "phone": phone,
        "website": website,
        "company": company,
    }
    try:
        respuesta = requests.post(users_url, json=usuario, timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Usuario creado con éxito (simulado; no queda guardado):")
        if respuesta.content:
            print(f"Info del usuario: {respuesta.text}")
    else:
        print(f"No se pudo crear el usuario (HTTP {respuesta.status_code}).")


def update_user(
    user_id: int,
    name: str,
    username: str,
    email: str,
    address: dict[str, str | dict[str, str]],
    phone: str,
    website: str,
    company: dict[str, str],
) -> None:
    """Actualiza los datos completos de un usuario existente."""
    usuario = {
        "name": name,
        "username": username,
        "email": email,
        "address": address,
        "phone": phone,
        "website": website,
        "company": company,
    }
    try:
        respuesta = requests.put(
            f"{users_url}/{user_id}", json=usuario, timeout=10
        )
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print("Usuario actualizado con éxito (simulado; no queda guardado):")
        if respuesta.content:
            print(f"Info del usuario: {respuesta.text}")
    else:
        print(f"No se pudo actualizar el usuario (HTTP {respuesta.status_code}).")


def delete_user(user_id: int) -> None:
    """Elimina el usuario indicado por su ID."""
    try:
        respuesta = requests.delete(f"{users_url}/{user_id}", timeout=10)
    except requests.exceptions.RequestException:
        print("No se pudo conectar con la API.")
        return

    if _respuesta_exitosa(respuesta):
        print(f"Usuario {user_id} eliminado con éxito (simulado; no queda guardado).")
    else:
        print(f"No se pudo eliminar el usuario (HTTP {respuesta.status_code}).")
