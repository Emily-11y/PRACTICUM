
from pathlib import Path
from collections import defaultdict, Counter
import csv
import json

BASE_DIR = Path(__file__).resolve().parent.parent

ORIGEN = BASE_DIR / "data" / "interim" / "pi_movies_reconstruido.csv"

SALIDA = BASE_DIR / "resultados" / "duplicados_por_id.csv"

SALIDA.parent.mkdir(parents=True, exist_ok=True)

csv.field_size_limit(100_000_000)

# Guardaremos firmas de cada registro, no todas
# las columnas completas en memoria.
import hashlib

registros = defaultdict(list)

with ORIGEN.open(
    "r", encoding="utf-8", newline=""
) as archivo:

    lector = csv.DictReader(
        archivo,
        delimiter=";",
        quotechar='"'
    )

    columnas = lector.fieldnames

    for numero, fila in enumerate(lector, start=2):

        identificador = fila["id"].strip()

        # Firma del registro completo
        contenido = json.dumps(
            fila,
            ensure_ascii=False,
            sort_keys=True
        )

        firma = hashlib.sha256(
            contenido.encode("utf-8")
        ).hexdigest()

        registros[identificador].append({
            "registro": numero,
            "titulo": fila["title"].strip(),
            "firma": firma,
            "datos": fila
        })

# Identificar grupos repetidos
duplicados = {
    identificador: lista
    for identificador, lista in registros.items()
    if len(lista) > 1
}

print("\n=== ANÁLISIS DE IDENTIFICADORES DUPLICADOS ===")

print(f"Identificadores únicos: {len(registros)}")
print(f"Identificadores repetidos: {len(duplicados)}")

total_adicional = sum(
    len(lista) - 1
    for lista in duplicados.values()
)

print(f"Registros adicionales por ID: {total_adicional}")

exactos = 0
diferentes = 0

with SALIDA.open(
    "w", encoding="utf-8-sig", newline=""
) as archivo:

    escritor = csv.writer(archivo)

    escritor.writerow([
        "id",
        "titulo",
        "cantidad_registros",
        "tipo_duplicado",
        "columnas_diferentes"
    ])

    for identificador, lista in duplicados.items():

        firmas = {item["firma"] for item in lista}

        if len(firmas) == 1:
            tipo = "EXACTO"
            exactos += 1
            diferencias = []

        else:
            tipo = "CON_DIFERENCIAS"
            diferentes += 1

            diferencias = []

            for columna in columnas:
                valores = {
                    item["datos"][columna]
                    for item in lista
                }

                if len(valores) > 1:
                    diferencias.append(columna)

        escritor.writerow([
            identificador,
            lista[0]["titulo"],
            len(lista),
            tipo,
            ", ".join(diferencias)
        ])

print(f"Grupos con registros idénticos: {exactos}")
print(f"Grupos con diferencias: {diferentes}")

print(f"\nReporte generado: {SALIDA}")

print("\nPRIMEROS 10 IDENTIFICADORES REPETIDOS:")

for identificador, lista in list(duplicados.items())[:10]:
    print(
        f"ID: {identificador} | "
        f"Título: {lista[0]['titulo']} | "
        f"Registros: {len(lista)}"
    )
