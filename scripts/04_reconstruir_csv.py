
from pathlib import Path
from collections import Counter
import csv

# 1. Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

ORIGEN = BASE_DIR / "data" / "raw" / "pi_movies_complete.csv"
DESTINO = BASE_DIR / "data" / "interim" / "pi_movies_reconstruido.csv"

DESTINO.parent.mkdir(parents=True, exist_ok=True)

# 2. Configuración del lector
csv.field_size_limit(100_000_000)

TOTAL_COLUMNAS = 28
COLUMNA_OVERVIEW = 9  # Índice 9 = décima columna

def es_id_valido(fila, indice_id):
    return fila[indice_id].strip().isdigit()

def reconstruir(fragmentos):
    """
    Reconstruye una película cuyo overview
    se dividió en varios registros.
    """
    primero = fragmentos[0]
    ultimo = fragmentos[-1]
    intermedios = fragmentos[1:-1]

    # Comprobar el patrón conocido
    if len(primero) != 10:
        raise ValueError("El primer fragmento no tiene 10 campos")

    if len(ultimo) != 19:
        raise ValueError("El último fragmento no tiene 19 campos")

    if any(len(f) != 1 for f in intermedios):
        raise ValueError("Fragmento intermedio inesperado")

    # Unir el texto de overview
    partes_overview = [
        primero[COLUMNA_OVERVIEW],
        *[f[0] for f in intermedios],
        ultimo[0],
    ]

    overview = "\n".join(partes_overview)

    # 9 columnas anteriores a overview
    # + overview reconstruido
    # + 18 columnas posteriores
    fila = primero[:COLUMNA_OVERVIEW] + [
        overview
    ] + ultimo[1:]

    if len(fila) != TOTAL_COLUMNAS:
        raise ValueError("La reconstrucción no tiene 28 campos")

    return fila


def main():
    leidos = 0
    escritos = 0
    reconstruidos = 0
    pendientes = []
    distribucion = Counter()
    identificadores = set()

    with ORIGEN.open(
        "r", encoding="utf-8-sig", newline=""
    ) as entrada, DESTINO.open(
        "w", encoding="utf-8", newline=""
    ) as salida:

        lector = csv.reader(
            entrada,
            delimiter=";",
            quotechar='"'
        )

        escritor = csv.writer(
            salida,
            delimiter=";",
            quotechar='"',
            quoting=csv.QUOTE_MINIMAL
        )

        encabezados = next(lector)
        assert len(encabezados) == TOTAL_COLUMNAS

        indice_id = encabezados.index("id")
        escritor.writerow(encabezados)

        for numero, fila in enumerate(lector, start=2):
            leidos += 1
            distribucion[len(fila)] += 1

            if len(fila) == TOTAL_COLUMNAS:

                if pendientes:
                    raise ValueError(
                        f"Secuencia incompleta antes del registro {numero}"
                    )

                fila_final = fila

            elif len(fila) == 10:

                if pendientes:
                    raise ValueError(
                        f"Nuevo inicio antes de cerrar el anterior: {numero}"
                    )

                pendientes = [fila]
                continue

            elif len(fila) == 1:

                if not pendientes:
                    raise ValueError(
                        f"Fragmento aislado en registro {numero}"
                    )

                pendientes.append(fila)
                continue

            elif len(fila) == 19:

                if not pendientes:
                    raise ValueError(
                        f"Final sin inicio en registro {numero}"
                    )

                pendientes.append(fila)
                fila_final = reconstruir(pendientes)

                reconstruidos += 1
                pendientes = []

            else:
                raise ValueError(
                    f"Estructura desconocida en registro {numero}: "
                    f"{len(fila)} campos"
                )

            if not es_id_valido(fila_final, indice_id):
                raise ValueError(
                    f"ID no numérico en registro {numero}"
                )

            identificadores.add(
                fila_final[indice_id].strip()
            )

            escritor.writerow(fila_final)
            escritos += 1

        if pendientes:
            raise ValueError(
                "El archivo terminó con una secuencia incompleta"
            )

    # Verificación adicional: lectura del resultado
    with DESTINO.open(
        "r", encoding="utf-8", newline=""
    ) as archivo:
        lector = csv.reader(
            archivo, delimiter=";", quotechar='"'
        )
        next(lector)

        verificados = 0
        for fila in lector:
            if len(fila) != TOTAL_COLUMNAS:
                raise ValueError(
                    "El archivo resultante contiene filas irregulares"
                )
            verificados += 1

    assert verificados == escritos

    print("\n=== RESULTADO DE RECONSTRUCCIÓN ===")
    print(f"Registros originales leídos: {leidos}")
    print(f"Registros reconstruidos: {reconstruidos}")
    print(f"Registros finales: {escritos}")
    print(f"Registros verificados: {verificados}")
    print(f"Identificadores únicos: {len(identificadores)}")

    print("\nDistribución original:")
    for campos, cantidad in sorted(distribucion.items()):
        print(f"{campos} campos: {cantidad}")

    print(f"\nArchivo generado: {DESTINO}")


if __name__ == "__main__":
    main()
