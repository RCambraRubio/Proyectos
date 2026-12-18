"""Repite el cálculo de auxiliares/funciones_simulacion.py entre varios procesos."""

import math
import os
import random
import time
from concurrent.futures import ProcessPoolExecutor

from auxiliares.funciones_simulacion import ejecutar_lote, funcion_normal


# CONFIGURACIÓN: modifica estos valores antes de ejecutar el archivo.
X = 10000  # Ejecuciones por proceso y vuelta.
Y = os.cpu_count() or 1  # Número de procesos en paralelo.
Z = 5  # Número de vueltas.
SEMILLA = None  # Usa un entero (por ejemplo, 42) para repetir los resultados.
ENTRADA_MIN = -5.0  # Límite inferior de la entrada aleatoria uniforme.
ENTRADA_MAX = 5.0  # Límite superior de la entrada aleatoria uniforme.
FUNCION = funcion_normal  # Función importada que ejecutará cada simulación.


def main() -> None:
    for nombre, valor in (("X", X), ("Y", Y), ("Z", Z)):
        if type(valor) is not int or valor <= 0:
            raise ValueError(f"{nombre} debe ser un entero mayor que cero.")
    for nombre, valor in (("ENTRADA_MIN", ENTRADA_MIN), ("ENTRADA_MAX", ENTRADA_MAX)):
        if not math.isfinite(valor):
            raise ValueError(f"{nombre} debe ser un número finito.")
    if ENTRADA_MIN >= ENTRADA_MAX:
        raise ValueError("ENTRADA_MIN debe ser menor que ENTRADA_MAX.")
    if not callable(FUNCION):
        raise ValueError("FUNCION debe ser una función importada de otro archivo.")

    semillas = random.Random(SEMILLA)
    total = 0
    suma_total = 0.0
    minimo_total = math.inf
    maximo_total = -math.inf
    inicio = time.perf_counter()
    print(f"X={X:,} | Y={Y} | Z={Z}")
    print(f"Simulaciones por vuelta: {X * Y:,}")
    print(f"Simulaciones previstas: {X * Y * Z:,}", flush=True)

    # Se reutiliza el grupo de procesos. Cada vuelta espera sus Y lotes
    # antes de iniciar la siguiente; cada lote hace exactamente X llamadas.
    with ProcessPoolExecutor(max_workers=Y) as executor:
        for vuelta in range(1, Z + 1):
            inicio_vuelta = time.perf_counter()
            tareas = [
                executor.submit(
                    ejecutar_lote, X, semillas.getrandbits(128),
                    ENTRADA_MIN, ENTRADA_MAX, FUNCION,
                )
                for _ in range(Y)
            ]
            resultados = [tarea.result() for tarea in tareas]
            cantidad = sum(r[0] for r in resultados)
            suma = math.fsum(r[1] for r in resultados)
            minimo = min(r[2] for r in resultados)
            maximo = max(r[3] for r in resultados)
            total += cantidad
            suma_total += suma
            minimo_total = min(minimo_total, minimo)
            maximo_total = max(maximo_total, maximo)
            print(
                f"Vuelta {vuelta}/{Z}: {cantidad:,} simulaciones | "
                f"promedio={suma / cantidad:.8f} | mínimo={minimo:.8f} | "
                f"máximo={maximo:.8f} | {time.perf_counter() - inicio_vuelta:.3f} s",
                flush=True,
            )

    print(
        f"Total: {total:,} simulaciones | promedio={suma_total / total:.8f} | "
        f"mínimo={minimo_total:.8f} | máximo={maximo_total:.8f} | "
        f"{time.perf_counter() - inicio:.3f} s"
    )


if __name__ == "__main__":
    # Necesario para iniciar procesos de forma segura en Windows.
    main()
