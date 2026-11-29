
import ast
import json
from datetime import date


def validar_id(valor):
    """Valida un identificador numérico positivo."""
    texto = str(valor).strip()

    if not texto.isdigit() or int(texto) <= 0:
        return None

    return int(texto)


def validar_numero_no_negativo(valor):
    """Valida un número mayor o igual que cero."""
    try:
        numero = float(str(valor).strip())
        if not (0 <= numero < float("inf")):
            return None
        return numero
    except (ValueError, TypeError):
        return None


def validar_fecha(valor):
    """Valida una fecha en formato AAAA-MM-DD."""
    try:
        return date.fromisoformat(str(valor).strip())
    except (ValueError, TypeError):
        return None


def interpretar_lista_anidada(valor):
    """Interpreta listas JSON o literales Python."""
    texto = str(valor).strip()

    if not texto:
        return None

    for funcion in (json.loads, ast.literal_eval):
        try:
            resultado = funcion(texto)
            if isinstance(resultado, list):
                return resultado
        except (ValueError, SyntaxError, TypeError):
            continue

    return None



def reparar_lista_sin_cierre(valor):
    """
    Repara únicamente listas que:
    1. Comienzan con [
    2. No terminan con ]
    3. Se pueden interpretar al añadir un cierre
    4. Contienen una lista de diccionarios

    Devuelve la lista reparada o None.
    """
    texto = str(valor).strip()

    if not texto.startswith("["):
        return None

    if texto.endswith("]"):
        return None

    candidato = texto + "]"

    try:
        resultado = ast.literal_eval(candidato)

        if isinstance(resultado, list) and all(
            isinstance(item, dict) for item in resultado
        ):
            return resultado

    except (ValueError, SyntaxError, TypeError):
        pass

    return None
