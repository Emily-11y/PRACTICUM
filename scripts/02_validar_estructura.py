
from pathlib import Path
from collections import Counter
import csv

# Configuración
BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "raw" / "pi_movies_complete.csv"

csv.field_size_limit(100_000_000)

# Contadores
total_registros = 0
distribucion_campos = Counter()
registros_irregulares = []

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
    columnas_esperadas = len(encabezados)

    for numero, fila in enumerate(lector, start=2):

        total_registros += 1
        cantidad_campos = len(fila)

        distribucion_campos[cantidad_campos] += 1

        if cantidad_campos != columnas_esperadas:
            registros_irregulares.append({
                "registro": numero,
                "campos": cantidad_campos
            })

print("\n=== VALIDACIÓN ESTRUCTURAL ===")
print(f"Columnas esperadas: {columnas_esperadas}")
print(f"Total de registros: {total_registros}")

print("\nDistribución de campos:")
for cantidad, frecuencia in sorted(distribucion_campos.items()):
    print(f"{cantidad} campos: {frecuencia} registros")

print("\nRegistros irregulares:")
for registro in registros_irregulares:
    print(registro)

print(f"\nTotal de registros irregulares: {len(registros_irregulares)}")
