"""Funciones para solicitar y validar entradas de consola."""


import re


def solicitar_entero(mensaje: str, minimo: int, maximo: int) -> int:
    """Solicita un entero dentro del rango indicado."""
    while True:
        try:
            valor = int(input(mensaje))
        except ValueError:
            print("Ingrese un número entero válido.")
            continue

        if minimo <= valor <= maximo:
            return valor
        print(f"El valor debe estar entre {minimo} y {maximo}.")


def solicitar_texto(mensaje: str, largo_maximo: int = 200) -> str:
    """Solicita texto no vacío con una longitud máxima."""
    while True:
        texto = input(mensaje).strip()
        if texto and len(texto) <= largo_maximo:
            return texto
        print(
            "El campo no puede estar vacío ni superar "
            f"{largo_maximo} caracteres."
        )


def solicitar_booleano(mensaje: str) -> bool:
    """Solicita una respuesta afirmativa o negativa y devuelve un booleano."""
    while True:
        respuesta = input(f"{mensaje} [s/n]: ").strip().lower()
        if respuesta in ("s", "si", "sí", "true"):
            return True
        if respuesta in ("n", "no", "false"):
            return False
        print('Responda con "s", "n", "si", "no", "true" o "false".')


def solicitar_email(mensaje: str) -> str:
    """Solicita una dirección de correo con formato básico válido."""
    while True:
        correo = input(mensaje).strip()
        if re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", correo):
            return correo
        print("Ingrese un correo válido (ejemplo: nombre@dominio.cl).")


def solicitar_url(mensaje: str) -> str:
    """Solicita una URL HTTP no vacía."""
    while True:
        url = input(mensaje).strip()
        if url.startswith(("http://", "https://")) and len(url) <= 2048:
            return url
        print("La URL debe comenzar con http:// o https:// y ser válida.")
