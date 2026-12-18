"""Cálculos del CSV. Edita calcular_resultado para cambiar la estadística final."""

import math
from dataclasses import dataclass


@dataclass
class ResumenLote:
    filas: int
    suma_ponderada: float
    suma_pesos: float
    minimo: float
    maximo: float


def resumir_lote(filas: list[list[str]], primera_fila: int) -> ResumenLote:
    """Calcula las sumas y los extremos de una parte del CSV."""
    productos = []
    pesos = []
    minimo = math.inf
    maximo = -math.inf
    for numero, fila in enumerate(filas, start=primera_fila):
        if len(fila) != 3:
            raise ValueError(f"Registro {numero}: se esperaban 3 campos.")
        identificador, texto_valor, texto_peso = fila
        try:
            int(identificador)
            valor = float(texto_valor)
            peso = float(texto_peso)
        except ValueError as error:
            raise ValueError(f"Registro {numero}: datos numéricos inválidos.") from error
        if not math.isfinite(valor) or not math.isfinite(peso) or peso < 0:
            raise ValueError(f"Registro {numero}: valor/peso no finito o peso negativo.")
        producto = valor * peso
        if not math.isfinite(producto):
            raise ValueError(f"Registro {numero}: valor por peso desborda el cálculo.")
        productos.append(producto)
        pesos.append(peso)
        minimo = min(minimo, valor)
        maximo = max(maximo, valor)
    return ResumenLote(len(filas), math.fsum(productos), math.fsum(pesos), minimo, maximo)


def calcular_resultado(resumen: ResumenLote) -> dict:
    """Elige aquí qué estadísticas mostrar a partir del resumen de TODO el CSV."""
    if resumen.suma_pesos == 0:
        raise ValueError("La suma de pesos es cero: no existe promedio ponderado.")
    return {
        "suma_pesos": resumen.suma_pesos,
        "promedio_ponderado": resumen.suma_ponderada / resumen.suma_pesos,
        "minimo": resumen.minimo,
        "maximo": resumen.maximo,
    }
