"""Genera datos de ejemplo reproducibles: python -m auxiliares.generar_csv."""

import csv
import random
from pathlib import Path


# CONFIGURACIÓN
ARCHIVO_CSV = Path(__file__).resolve().parent.parent / "datos.csv"
NUM_FILAS = 1_000_000
SEMILLA = 42
VALOR_MIN = -1000.0
VALOR_MAX = 1000.0
PESO_MIN = 0.01
PESO_MAX = 10.0


if __name__ == "__main__":
    generador = random.Random(SEMILLA)
    # "x" evita sobrescribir por accidente un CSV existente.
    with ARCHIVO_CSV.open("x", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(("id_entrada", "valor", "peso"))
        for identificador in range(1, NUM_FILAS + 1):
            escritor.writerow((
                identificador,
                f"{generador.uniform(VALOR_MIN, VALOR_MAX):.6f}",
                f"{generador.uniform(PESO_MIN, PESO_MAX):.6f}",
            ))
    print(f"CSV creado: {ARCHIVO_CSV} ({NUM_FILAS:,} filas de datos)")
