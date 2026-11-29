
from pathlib import Path
from collections import Counter
import ast
import csv
import json

BASE_DIR = Path(__file__).resolve().parent.parent

ORIGEN = (
    BASE_DIR / "data" / "processed"
    / "pi_movies_unicos.csv"
)

csv.field_size_limit(100_000_000)

COLUMNAS_ANIDADAS = [
    "belongs_to_collection",
    "genres",
    "production_companies",
    "production_countries",
    "spoken_languages",
    "keywords",
    "cast",
    "crew",
    "ratings",
]


def interpretar_estructura(texto):
    """
    Intenta interpretar el contenido como JSON.
    Si falla, intenta la representación literal de Python.
    """
    texto = texto.strip()

    if not texto:
        return None, "VACIO"

    try:
        return json.loads(texto), "JSON"
    except (json.JSONDecodeError, ValueError):
        pass

    try:
        return ast.literal_eval(texto), "PYTHON"
    except (ValueError, SyntaxError, MemoryError):
        return None, "ERROR"


def main():
    estadisticas = {
        columna: Counter()
        for columna in COLUMNAS_ANIDADAS
    }

    claves = {
        columna: Counter()
        for columna in COLUMNAS_ANIDADAS
    }

    with ORIGEN.open(
        "r", encoding="utf-8", newline=""
    ) as archivo:

        lector = csv.DictReader(
            archivo,
            delimiter=";",
            quotechar='"'
        )

        total = 0

        for fila in lector:
            total += 1

            for columna in COLUMNAS_ANIDADAS:
                valor, formato = interpretar_estructura(
                    fila[columna]
                )

                estadisticas[columna][formato] += 1

                if valor is None:
                    continue

                estadisticas[columna][
                    type(valor).__name__
                ] += 1

                if isinstance(valor, dict):
                    claves[columna].update(valor.keys())

                elif isinstance(valor, list):
                    for elemento in valor:
                        if isinstance(elemento, dict):
                            claves[columna].update(
                                elemento.keys()
                            )

    print("=== ANÁLISIS DE ESTRUCTURAS ANIDADAS ===")
    print(f"Películas analizadas: {total}")

    for columna in COLUMNAS_ANIDADAS:
        print("\n" + "=" * 55)
        print(f"COLUMNA: {columna}")

        print("\nFormatos y estructuras:")
        for tipo, cantidad in estadisticas[columna].items():
            print(f"  {tipo}: {cantidad}")

        print("\nClaves internas:")
        for clave, cantidad in claves[columna].most_common():
            print(f"  {clave}: {cantidad}")


if __name__ == "__main__":
    main()
