"""Cambia funcion_normal para probar tu propio cálculo: entra un número y sale otro."""

import math
import random
from typing import Callable


def funcion_normal(valor: float) -> float:
    """Ejemplo: densidad normal, con su configuración dentro de la función."""
    media = 0.0
    desviacion = 1.0
    return math.exp(-0.5 * ((valor - media) / desviacion) ** 2) / (
        desviacion * math.sqrt(2.0 * math.pi)
    )


def ejecutar_lote(
    ejecuciones: int,
    semilla: int,
    minimo_entrada: float,
    maximo_entrada: float,
    funcion: Callable[[float], float],
) -> tuple[int, float, float, float]:
    """Ejecuta X simulaciones con un generador aleatorio propio del lote."""
    generador = random.Random(semilla)
    suma = 0.0
    minimo = math.inf
    maximo = -math.inf

    for _ in range(ejecuciones):
        entrada = generador.uniform(minimo_entrada, maximo_entrada)
        resultado = funcion(entrada)
        if not math.isfinite(resultado):
            raise ValueError("La función debe devolver un número finito.")
        suma += resultado
        minimo = min(minimo, resultado)
        maximo = max(maximo, resultado)

    # Se devuelven resúmenes para no transportar X resultados entre procesos.
    return ejecuciones, suma, minimo, maximo


