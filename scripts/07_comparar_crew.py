
from pathlib import Path
from collections import defaultdict
import csv
import ast
import hashlib

BASE_DIR = Path(__file__).resolve().parent.parent

ARCHIVO = (
    BASE_DIR / "data" / "interim"
    / "pi_movies_reconstruido.csv"
)

ID_BUSCADO = "159849"

csv.field_size_limit(100_000_000)

# Agrupar las distintas versiones de crew
versiones = defaultdict(list)
detalles = {}

with ARCHIVO.open(
    "r",
    encoding="utf-8",
    newline=""
) as archivo:

    lector = csv.DictReader(
        archivo,
        delimiter=";",
        quotechar='"'
    )

    for numero, fila in enumerate(lector, start=2):

        if fila["id"].strip() != ID_BUSCADO:
            continue

        crew_texto = fila["crew"].strip()

        firma = hashlib.sha256(
            crew_texto.encode("utf-8")
        ).hexdigest()

        versiones[firma].append(numero)

        if firma not in detalles:
            try:
                crew = ast.literal_eval(crew_texto)
                if not isinstance(crew, list):
                    raise ValueError("crew no es una lista")

                detalles[firma] = crew

            except (ValueError, SyntaxError) as error:
                print(
                    f"No se pudo interpretar crew "
                    f"del registro {numero}: {error}"
                )
                detalles[firma] = None

print("=== COMPARACIÓN DE CREW ===")
print(f"Película ID: {ID_BUSCADO}")

print(
    "Total de registros:",
    sum(len(v) for v in versiones.values())
)

print("Versiones distintas:", len(versiones))

for indice, (firma, registros) in enumerate(
    versiones.items(), start=1
):
    print(f"\n{'=' * 50}")
    print(f"VERSIÓN {indice}")
    print(f"Registros: {registros}")

    crew = detalles[firma]

    if crew is None:
        print("Estructura no interpretable")
        continue

    print(f"Integrantes de crew: {len(crew)}")

    for persona in crew:
        if not isinstance(persona, dict):
            print("Elemento inesperado:", str(persona)[:100])
            continue

        print(
            f"ID: {persona.get('id')} | "
            f"Nombre: {persona.get('name')} | "
            f"Departamento: {persona.get('department')} | "
            f"Cargo: {persona.get('job')}"
        )

print("\n=== FIN DEL ANÁLISIS ===")
