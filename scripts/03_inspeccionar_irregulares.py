
from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "data" / "raw" / "pi_movies_complete.csv"

csv.field_size_limit(100_000_000)

def resumir(valor, limite=120):
    """Muestra una parte del contenido sin imprimir campos enormes."""
    return repr(valor[:limite])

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
    total_columnas = len(encabezados)

    for numero, fila in enumerate(lector, start=2):

        if len(fila) != total_columnas:

            print("\n" + "=" * 65)
            print(f"REGISTRO: {numero}")
            print(f"CAMPOS: {len(fila)}")
            print(f"LÍNEA FÍSICA FINAL: {lector.line_num}")

            print("\nPRIMEROS CAMPOS:")
            for i, valor in enumerate(fila[:3]):
                print(f"Campo {i + 1}: {resumir(valor)}")

            print("\nÚLTIMOS CAMPOS:")
            inicio = max(0, len(fila) - 3)

            for i in range(inicio, len(fila)):
                print(
                    f"Campo {i + 1}: {resumir(fila[i])}"
                )

            print("=" * 65)
