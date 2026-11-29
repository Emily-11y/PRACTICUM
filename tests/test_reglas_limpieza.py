
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(
    0, str(BASE_DIR / "scripts" / "pfr01")
)

from reglas_limpieza import (
    validar_id,
    validar_numero_no_negativo,
    validar_fecha,
    interpretar_lista_anidada,
    reparar_lista_sin_cierre,
)

def ejecutar_pruebas():
    assert validar_id("100") == 100
    assert validar_id("-5") is None

    assert validar_numero_no_negativo("1350000") == 1350000
    assert validar_numero_no_negativo("-100") is None

    assert validar_fecha("1998-03-05") is not None
    assert validar_fecha("1998-99-99") is None

    assert interpretar_lista_anidada(
        "[{'id': 35, 'name': 'Comedy'}]"
    ) == [{"id": 35, "name": "Comedy"}]

    assert interpretar_lista_anidada(
        '[{"id": 35, "name": "Comedy"}]'
    ) == [{"id": 35, "name": "Comedy"}]

    print("Todas las pruebas se ejecutaron correctamente.")


    # Caso real: película 100089
    texto_incompleto = (
        "[{'id': 12, 'name': 'Adventure'}, "
        "{'id': 27, 'name': 'Horror'}, "
        "{'id': 28, 'name': 'Action'}, "
        "{'id': 53, 'name': 'Thriller'}, "
        "{'id': 878, 'name': 'Science Fiction'}"
    )

    resultado = reparar_lista_sin_cierre(texto_incompleto)

    assert resultado is not None
    assert len(resultado) == 5
    assert resultado[-1]["name"] == "Science Fiction"

    print("Reparación controlada: prueba superada.")



if __name__ == "__main__":
    ejecutar_pruebas()
