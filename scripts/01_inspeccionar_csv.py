
from pathlib import Path
import csv

# Permitir campos de hasta 100 millones de bytes
csv.field_size_limit(100_000_000)

# Directorio principal del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Archivo CSV original
CSV_PATH = BASE_DIR / "data" / "raw" / "pi_movies_complete.csv"

# Comprobar que existe
if not CSV_PATH.is_file():
    raise FileNotFoundError(f"No se encontró: {CSV_PATH}")

# Mostrar información básica
tamano_mb = CSV_PATH.stat().st_size / (1024 ** 2)

print("=== DIAGNÓSTICO INICIAL DEL CSV ===")
print(f"Archivo: {CSV_PATH.name}")
print(f"Tamaño: {tamano_mb:.2f} MiB")

# Leer únicamente el encabezado y dos registros
with CSV_PATH.open(
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as archivo:

    lector = csv.reader(
        archivo,
        delimiter=";",
        quotechar='"'
    )

    encabezados = next(lector)

    print(f"\nNúmero de columnas: {len(encabezados)}")
    print("\nCOLUMNAS IDENTIFICADAS:")

    for numero, columna in enumerate(encabezados, start=1):
        print(f"{numero:02d}. {columna}")

    print("\nPRIMEROS DOS REGISTROS:")

    for numero, fila in enumerate(lector, start=1):
        if numero > 2:
            break

        print(f"\nRegistro {numero}:")
        print(f"Campos encontrados: {len(fila)}")

        for columna, valor in zip(encabezados, fila):
            # Evitamos imprimir campos enormes como ratings
            valor_corto = valor[:100].replace("\n", " ")
            print(f"  {columna}: {valor_corto}")
