# Despliegue

## En palabras simples

Un modelo dentro de un notebook no le sirve a nadie más. Desplegar es ponerlo donde alguien (una persona u otro
programa) pueda darle datos y recibir una predicción, sin abrir tu notebook.

## Para qué sirve

Para que la predicción llegue **a tiempo** a quien toma la decisión definida en el
[planteamiento](../01-basico/01-planteamiento-del-problema.md).

## Cómo funciona

**1. Elegir la forma.** La más simple que cumpla:

| Forma | Cómo funciona | Cuándo |
|-------|---------------|--------|
| **Por lotes** (*batch*) | Un script corre cada noche y guarda las predicciones | La decisión puede esperar; es lo más simple |
| **En línea** (API) | Se pide y se responde al instante | Se necesita al momento, caso por caso |
| **Embebido** | El modelo va dentro de la aplicación | Sin conexión o con latencia mínima |

**2. Entrenar la versión final.** Ya elegido y evaluado el modelo, se suele reentrenar con **todos** los datos. La
métrica que se reporta sigue siendo la de prueba.

**3. Guardar todo lo necesario:**

- El **pipeline completo**, no solo la regresión.
- Las versiones de las librerías.
- Metadatos: fecha, datos usados, columnas esperadas, métrica y rango de las variables.

**4. Validar lo que entra.** Los datos reales llegan con columnas faltantes, unidades equivocadas o valores absurdos.
Un modelo lineal **no avisa**: multiplica y responde algo.

**5. Tener un plan B.** Si el modelo falla o la entrada es inválida, ¿qué se responde? La línea base suele servir.

**6. Comprobar.** La predicción del modelo guardado debe ser idéntica a la del notebook para la misma entrada.

## Ejemplo

```python
import json
from datetime import date

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# --- entrenar.py ---
rng = np.random.default_rng(42)
X = pd.DataFrame({"km": rng.uniform(1, 15, 300), "paquetes": rng.integers(1, 8, 300)})
y = 8 + 3 * X["km"] + 2 * X["paquetes"] + rng.normal(0, 4, 300)
modelo = make_pipeline(StandardScaler(), LinearRegression()).fit(X, y)

joblib.dump(modelo, "modelo.joblib")
metadatos = {
    "version": "1.0.0",
    "entrenado": date.today().isoformat(),
    "sklearn": sklearn.__version__,
    "rangos": {c: [float(X[c].min()), float(X[c].max())] for c in X.columns},
    "respaldo": float(y.mean()),
}
with open("modelo.json", "w") as f:
    json.dump(metadatos, f, indent=2)

# --- predecir.py ---
modelo = joblib.load("modelo.joblib")
with open("modelo.json") as f:
    meta = json.load(f)

def predecir(pedido: dict) -> dict:
    faltan = [c for c in meta["rangos"] if pedido.get(c) is None]
    if faltan:
        return {"minutos": meta["respaldo"], "aviso": f"faltan {faltan}: se usa el promedio"}

    fuera = [c for c, (lo, hi) in meta["rangos"].items() if not lo <= pedido[c] <= hi]
    fila = pd.DataFrame([pedido])[list(meta["rangos"])]      # mismas columnas y orden
    minutos = max(0.0, float(modelo.predict(fila)[0]))       # nunca tiempos negativos
    return {"minutos": round(minutos, 1), "aviso": f"fuera de rango: {fuera}" if fuera else None}

predecir({"km": 6, "paquetes": 2})         # normal
predecir({"km": 6000, "paquetes": 2})      # alguien mandó metros: avisa
predecir({"km": 6})                        # falta un dato: respaldo
```

Para una API, esa misma función `predecir` se expone con una librería como FastAPI. La lógica no cambia.

## Cuándo falla

- **Preparación distinta al usarlo:** se escaló en el notebook, pero no en el servicio. Las predicciones salen mal y sin
  ningún error.
- **Versiones diferentes:** un modelo guardado con una versión de scikit-learn puede no cargar, o comportarse distinto,
  en otra.
- **Abrir archivos `.joblib` ajenos:** al cargarlos se puede ejecutar código malicioso. Solo los de confianza.
- **Variables que no existen a tiempo:** el dato aparece en la base mañana, pero la predicción es hoy.
- **Olvidar deshacer la transformación de $y$:** se entrega el logaritmo de los minutos.

## Resumen

1. Empieza por lotes salvo que la decisión exija una respuesta inmediata.
2. Guarda el pipeline completo con sus versiones y metadatos.
3. Valida la entrada y ten un respaldo: el modelo no avisa cuando le llega basura.

## Practica

- ¿Lotes o en línea? (a) Planear la ruta de mañana. (b) Mostrar el tiempo de llegada al confirmar un pedido.
- ¿Qué más validarías en `predecir`? Piensa en tipos de datos y en valores negativos.

Ejercicio guiado: [8. Del notebook al mundo real](../../ejercicios/08-del-notebook-al-mundo-real.ipynb).
