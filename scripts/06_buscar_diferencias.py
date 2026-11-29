
from pathlib import Path
import csv

# 1. Definir las rutas
BASE_DIR = Path(__file__).resolve().parent.parent

ARCHIVO = BASE_DIR / "resultados" / "duplicados_por_id.csv"

# 2. Comprobar que el archivo existe
if not ARCHIVO.is_file():
    raise FileNotFoundError(
        f"No se encontró el archivo: {ARCHIVO}"
    )

# 3. Buscar registros con diferencias
encontrados = 0

with ARCHIVO.open(
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as archivo:

    lector = csv.DictReader(archivo)

    print("=== REGISTROS CON DIFERENCIAS ===\n")

    for fila in lector:

        if fila["tipo_duplicado"] == "CON_DIFERENCIAS":

            encontrados += 1

            print(f"ID: {fila['id']}")
            print(f"Título: {fila['titulo']}")
            print(
                f"Cantidad de registros: "
                f"{fila['cantidad_registros']}"
            )
            print(
                f"Columnas diferentes: "
                f"{fila['columnas_diferentes']}"
            )
            print("-" * 50)

print(f"\nTotal de grupos encontrados: {encontrados}")
