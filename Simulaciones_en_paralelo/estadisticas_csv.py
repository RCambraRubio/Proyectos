"""Lee un CSV por partes y calcula sus estadísticas en paralelo."""

import csv
import math
import os
import time
from concurrent.futures import ProcessPoolExecutor
from itertools import islice
from pathlib import Path

from auxiliares.funciones_csv import ResumenLote, calcular_resultado, resumir_lote


# CONFIGURACIÓN
ARCHIVO_CSV = Path(__file__).with_name("datos.csv")
TAMANO_LOTE = 10_000  # X: filas por lote.
Y = min(4, os.cpu_count() or 1)  # Procesos en paralelo.
# Las vueltas se determinan por el tamaño del CSV, sin repetir registros.


def calcular_estadisticas(
    ruta: Path = ARCHIVO_CSV,
    tamano_lote: int = TAMANO_LOTE,
    procesos: int = Y,
) -> dict:
    """Combina sumas de los lotes, sin promediar sus promedios."""
    for nombre, valor in (("TAMANO_LOTE", tamano_lote), ("Y", procesos)):
        if type(valor) is not int or valor <= 0:
            raise ValueError(f"{nombre} debe ser un entero mayor que cero.")
    total_filas = total_lotes = vueltas = 0
    suma_ponderada = suma_pesos = 0.0
    minimo = math.inf
    maximo = -math.inf
    with Path(ruta).open(newline="", encoding="utf-8-sig") as archivo:
        lector = csv.reader(archivo)
        if next(lector, None) != ["id_entrada", "valor", "peso"]:
            raise ValueError("El encabezado debe ser: id_entrada,valor,peso.")
        primera_fila = 1
        with ProcessPoolExecutor(max_workers=procesos) as executor:
            while True:
                # Solo mantenemos en memoria una parte del archivo.
                tareas = []
                for _ in range(procesos):
                    lote = list(islice(lector, tamano_lote))
                    if not lote:
                        break
                    tareas.append(executor.submit(resumir_lote, lote, primera_fila))
                    primera_fila += len(lote)
                if not tareas:
                    break
                resultados = [tarea.result() for tarea in tareas]
                total_filas += sum(r.filas for r in resultados)
                total_lotes += len(resultados)
                vueltas += 1
                suma_ponderada = math.fsum([suma_ponderada] + [r.suma_ponderada for r in resultados])
                suma_pesos = math.fsum([suma_pesos] + [r.suma_pesos for r in resultados])
                minimo = min(minimo, *(r.minimo for r in resultados))
                maximo = max(maximo, *(r.maximo for r in resultados))
    if total_filas == 0:
        raise ValueError("El CSV no contiene filas de datos.")
    if not math.isfinite(suma_ponderada) or not math.isfinite(suma_pesos):
        raise ValueError("Las sumas desbordan la precisión numérica disponible.")
    resumen = ResumenLote(total_filas, suma_ponderada, suma_pesos, minimo, maximo)
    return {
        "filas": total_filas,
        "lotes": total_lotes,
        "vueltas": vueltas,
        **calcular_resultado(resumen),
    }


if __name__ == "__main__":
    inicio = time.perf_counter()
    resultado = calcular_estadisticas()
    print(f"\nFilas: {resultado['filas']:,}")
    print(f"Lotes: {resultado['lotes']} | Vueltas: {resultado['vueltas']} | Procesos: {Y}")
    for nombre, valor in resultado.items():
        if nombre not in ("filas", "lotes", "vueltas"):
            print(f"{nombre.replace('_', ' ').capitalize()}: {valor:.8f}")
    print(f"Tiempo: {time.perf_counter() - inicio:.3f} s")
