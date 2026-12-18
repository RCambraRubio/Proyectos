# Simulaciones en paralelo

Imagina que repartes una tarea entre varios ayudantes: cada uno hace una parte y al final juntas los resultados. Eso hace este proyecto con varios procesos de Python.

Necesitas **Python 3.9 o posterior**. No hay que instalar paquetes.

Los dos programas principales están aquí. Los cálculos de apoyo están en `auxiliares/`.

## 1. Ejecutar simulaciones

Abre una terminal en esta carpeta y escribe:

```powershell
python simulaciones.py
```

El programa prueba un cálculo con números aleatorios. Al terminar muestra el promedio, el menor resultado, el mayor y el tiempo empleado.

Para cambiar cuánto trabaja, edita estas líneas de `simulaciones.py`:

```python
X = 10000  # Cálculos que hace cada ayudante en una vuelta.
Y = 4      # Hasta 4 ayudantes a la vez.
Z = 5      # Vueltas.
```

Así se hacen `10000 × 4 × 5 = 200000` cálculos. Usa enteros mayores que cero. Por defecto, `Y` se ajusta al número de CPU disponibles.

Para cambiar **qué se calcula**, abre `auxiliares/funciones_simulacion.py` y edita `funcion_normal`. Por ejemplo, para calcular cuadrados:

```python
def funcion_normal(valor: float) -> float:
    return valor * valor
```

La función recibe un número y debe devolver otro número finito. Déjala definida directamente en el archivo para que funcione en Windows.

En `simulaciones.py` también puedes cambiar `ENTRADA_MIN` y `ENTRADA_MAX`, los límites de los números que se prueban. Pon `SEMILLA = 42` para repetir las mismas entradas con la misma configuración.

## 2. Analizar un CSV

Este es otro ejemplo, independiente de las simulaciones:

```powershell
python estadisticas_csv.py
```

Lee `datos.csv` por partes, sin cargarlo entero en memoria. Muestra cuántas filas hay, el menor y el mayor valor, y un promedio donde cada valor cuenta según su peso.

**El CSV incluido es una muestra pequeña de unos 100 KB.** Para probarlo con datos reales, sustituye `datos.csv` por un archivo más grande con el mismo formato. Para probar con más datos de ejemplo, aumenta `NUM_FILAS` en `auxiliares/generar_csv.py` y sigue el paso «Crear datos» de abajo.

Por ejemplo: un valor de 10 con peso 1 y otro de 20 con peso 3 dan un promedio de `(10 + 20 × 3) / 4 = 17,5`.

El CSV debe tener este formato, con comas entre columnas y punto para los decimales:

```csv
id_entrada,valor,peso
1,10.0,1.0
2,20.0,3.0
```

Usa identificadores enteros, valores finitos y pesos no negativos. Algún peso debe ser mayor que cero. Los pesos cero también cuentan para el mínimo y el máximo.

Puedes cambiar `ARCHIVO_CSV`, `TAMANO_LOTE` (filas por parte) y `Y` (procesos) al principio de `estadisticas_csv.py`.

### ¿Y si quiero calcular otra cosa?

Edita **`calcular_resultado` en `auxiliares/funciones_csv.py`**. Recibe el resumen de todo el archivo y decide qué resultados devolver. Ahora devuelve el promedio ponderado, la suma de pesos, el mínimo y el máximo.

Por ejemplo, para mostrar solo la diferencia entre el mayor y el menor valor, sustituye esa función por:

```python
def calcular_resultado(resumen: ResumenLote) -> dict:
    return {"rango": resumen.maximo - resumen.minimo}
```

Ejecuta otra vez `python estadisticas_csv.py`: mostrará `Rango` automáticamente.

El resumen contiene `filas`, `suma_ponderada` (suma de valor × peso), `suma_pesos`, `minimo` y `maximo`. Devuelve un diccionario con nombres y resultados numéricos. Si necesitas otros datos, cambia también `ResumenLote` y `resumir_lote` en ese archivo y la combinación de los lotes en `calcular_estadisticas`, dentro de `estadisticas_csv.py`. Por ejemplo, la mediana necesita información que el resumen actual no guarda.

## Extras

- **Crear datos:** cambia el nombre de salida en `auxiliares/generar_csv.py` y ejecuta `python -m auxiliares.generar_csv`. No sobrescribe archivos existentes. Después indica ese nombre en `estadisticas_csv.py`.
- **En Windows:** ejecuta los archivos completos y conserva el bloque `if __name__ == "__main__":`.
- **Si `python` no funciona:** prueba con `py`.
