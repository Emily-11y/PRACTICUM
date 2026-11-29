
from pathlib import Path
import csv

from reglas_limpieza import (
    validar_id,
    validar_numero_no_negativo,
    validar_fecha,
    interpretar_lista_anidada,
)

BASE_DIR = Path(__file__).resolve().parents[2]

CSV_PATH = (
    BASE_DIR / "data" / "processed"
    / "pi_movies_unicos.csv"
)

csv.field_size_limit(100_000_000)

total = 0
errores = {
    "id": 0,
    "budget": 0,
    "revenue": 0,
    "release_date": 0,
    "genres": 0,
}

MAX_REGISTROS = 100

with CSV_PATH.open(
    "r", encoding="utf-8", newline=""
) as archivo:

    lector = csv.DictReader(
        archivo,
        delimiter=";"
    )

    for fila in lector:
        if total >= MAX_REGISTROS:
            break

        total += 1

        if validar_id(fila["id"]) is None:
            errores["id"] += 1

        if validar_numero_no_negativo(fila["budget"]) is None:
            errores["budget"] += 1

        if validar_numero_no_negativo(fila["revenue"]) is None:
            errores["revenue"] += 1

        fecha = fila["release_date"].strip()
        if fecha and validar_fecha(fecha) is None:
            errores["release_date"] += 1

        
        if interpretar_lista_anidada(fila["genres"]) is None:
            errores["genres"] += 1

            print("\n=== INCIDENCIA EN GENRES ===")
            print("ID:", fila["id"].strip())
            print("Película:", fila["title"].strip())
            print("Valor original:", repr(fila["genres"][:250]))

            if not fila["genres"].strip():
                print("Clasificación: VALOR VACÍO")
            else:
                print("Clasificación: NO INTERPRETABLE")


print("=== VALIDACIÓN SOBRE DATOS REALES ===")
print(f"Películas analizadas: {total}")

for campo, cantidad in errores.items():
    print(f"{campo}: {cantidad} incidencias")
