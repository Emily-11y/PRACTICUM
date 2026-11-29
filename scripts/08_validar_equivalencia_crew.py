
from pathlib import Path
from collections import Counter
import csv
import ast
import json

BASE_DIR = Path(__file__).resolve().parent.parent

ARCHIVO = (
    BASE_DIR / "data" / "interim"
    / "pi_movies_reconstruido.csv"
)

ID_BUSCADO = "159849"

csv.field_size_limit(100_000_000)

versiones = {}

with ARCHIVO.open(
    "r", encoding="utf-8", newline=""
) as archivo:

    lector = csv.DictReader(
        archivo, delimiter=";", quotechar='"'
    )

    for fila in lector:

        if fila["id"].strip() != ID_BUSCADO:
            continue

        crew = ast.literal_eval(fila["crew"].strip())

        # Representar cada objeto de forma canónica
        elementos = [
            json.dumps(
                integrante,
                sort_keys=True,
                ensure_ascii=False
            )
            for integrante in crew
        ]

        # Counter conserva la multiplicidad de elementos
        firma = tuple(sorted(Counter(elementos).items()))

        versiones.setdefault(firma, 0)
        versiones[firma] += 1

print("=== VALIDACIÓN SEMÁNTICA DE CREW ===")
print(f"ID: {ID_BUSCADO}")
print(f"Registros analizados: {sum(versiones.values())}")
print(f"Versiones distintas sin considerar orden: {len(versiones)}")

if len(versiones) == 1:
    print("\nRESULTADO: EQUIVALENTES")
    print("Las listas contienen los mismos elementos.")
    print("La diferencia original corresponde únicamente al orden.")
else:
    print("\nRESULTADO: NO EQUIVALENTES")
    print("Existen diferencias en el contenido o multiplicidad.")
