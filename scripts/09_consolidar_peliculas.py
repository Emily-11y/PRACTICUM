
from pathlib import Path
import csv
import json
import ast
from collections import Counter

BASE_DIR = Path(__file__).resolve().parent.parent

ORIGEN = BASE_DIR / "data" / "interim" / "pi_movies_reconstruido.csv"
DESTINO = BASE_DIR / "data" / "processed" / "pi_movies_unicos.csv"
AUDITORIA = BASE_DIR / "resultados" / "registros_excluidos.csv"

DESTINO.parent.mkdir(parents=True, exist_ok=True)
AUDITORIA.parent.mkdir(parents=True, exist_ok=True)

csv.field_size_limit(100_000_000)


def normalizar_crew(texto):
    """Compara crew sin importar el orden de sus elementos."""
    datos = ast.literal_eval(texto.strip())

    if not isinstance(datos, list):
        raise ValueError("crew no es una lista")

    elementos = [
        json.dumps(item, sort_keys=True, ensure_ascii=False)
        for item in datos
    ]

    return tuple(sorted(Counter(elementos).items()))


def registros_equivalentes(actual, anterior):
    """Comprueba todas las columnas, tratando crew por separado."""
    if actual.keys() != anterior.keys():
        return False

    for columna in actual:
        if columna == "crew":
            if normalizar_crew(actual[columna]) != normalizar_crew(
                anterior[columna]
            ):
                return False
        elif actual[columna] != anterior[columna]:
            return False

    return True


def main():
    vistos = {}
    total = 0
    conservados = 0
    excluidos = 0

    with ORIGEN.open(
        "r", encoding="utf-8", newline=""
    ) as entrada, DESTINO.open(
        "w", encoding="utf-8", newline=""
    ) as salida, AUDITORIA.open(
        "w", encoding="utf-8-sig", newline=""
    ) as auditoria:

        lector = csv.DictReader(entrada, delimiter=";")
        columnas = lector.fieldnames

        escritor = csv.DictWriter(
            salida,
            fieldnames=columnas,
            delimiter=";"
        )

        escritor_auditoria = csv.writer(auditoria)
        escritor_auditoria.writerow([
            "registro_excluido",
            "id_pelicula",
            "titulo",
            "registro_conservado",
            "motivo"
        ])

        escritor.writeheader()

        for numero, fila in enumerate(lector, start=2):
            total += 1
            identificador = fila["id"].strip()

            if identificador not in vistos:
                vistos[identificador] = {
                    "registro": numero,
                    "datos": fila
                }

                escritor.writerow(fila)
                conservados += 1
                continue

            anterior = vistos[identificador]

            if not registros_equivalentes(
                fila, anterior["datos"]
            ):
                raise ValueError(
                    f"Conflicto no resuelto para ID {identificador}, "
                    f"registro {numero}"
                )

            escritor_auditoria.writerow([
                numero,
                identificador,
                fila["title"].strip(),
                anterior["registro"],
                "Duplicado equivalente"
            ])

            excluidos += 1

    print("=== CONSOLIDACIÓN DE PELÍCULAS ===")
    print(f"Registros de entrada: {total}")
    print(f"Registros conservados: {conservados}")
    print(f"Registros excluidos: {excluidos}")

    assert total == conservados + excluidos

    print(f"\nCSV depurado: {DESTINO}")
    print(f"Reporte de auditoría: {AUDITORIA}")


if __name__ == "__main__":
    main()
