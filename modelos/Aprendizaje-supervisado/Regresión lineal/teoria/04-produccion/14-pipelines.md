# Pipelines

## En palabras simples

Es una línea de ensamblaje: entran datos crudos por un lado y sale la predicción por el otro. Todos los pasos
(rellenar, escalar, codificar, predecir) viven en **un solo objeto** y se ejecutan siempre en el mismo orden.

Lo básico de `fit`, `transform` y `predict` está en
[Fundamentos: scikit-learn](../../../../../fundamentos/02-herramientas.md#scikit-learn).

## Para qué sirve

- **Evita la fuga de preparación:** en validación cruzada, cada corte vuelve a aprender medias y categorías solo con
  su parte de entrenamiento.
- **Evita diferencias entre entrenar y usar:** los mismos pasos se aplican a los datos nuevos.
- **Se guarda como una unidad:** un archivo contiene la preparación y el modelo.

## Cómo funciona

| Pieza | Para qué |
|-------|----------|
| `Pipeline` | Encadena pasos: la salida de uno es la entrada del siguiente |
| `ColumnTransformer` | Aplica pasos distintos a columnas distintas |
| `FunctionTransformer` | Convierte una función tuya en un paso |
| `TransformedTargetRegressor` | Transforma $y$ al entrenar y deshace al predecir |
| `GridSearchCV` | Prueba combinaciones de hiperparámetros con validación cruzada |

Lo que ocurre por dentro:

- `pipeline.fit(X, y)` → `fit_transform` en cada paso intermedio y `fit` en el último.
- `pipeline.predict(X)` → solo `transform` en los intermedios y `predict` en el último. **No aprende nada nuevo.**

**Nombrar hiperparámetros:** se usa `paso__parametro`, con doble guion bajo. Se puede anidar: `preparar__num__imputar__strategy`.

**Qué va dentro y qué va fuera:**

| Dentro del pipeline | Fuera (antes) |
|---------------------|---------------|
| Imputar, escalar, codificar, seleccionar variables | Corregir errores evidentes, quitar duplicados |
| Variables calculadas con la misma fila (`km × trafico`) | Retrasos y medias móviles: necesitan otras filas |

## Ejemplo

```python
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

rng = np.random.default_rng(42)
n = 400
X = pd.DataFrame({
    "km": rng.uniform(1, 15, n),
    "paquetes": rng.integers(1, 8, n).astype(float),
    "zona": rng.choice(["norte", "sur", "centro"], n),
})
y = 8 + 3 * X["km"] + 2 * X["paquetes"] + X["zona"].map({"norte": 0, "sur": 6, "centro": 10}) + rng.normal(0, 4, n)
X.loc[rng.choice(n, 30, replace=False), "km"] = np.nan        # faltantes

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

preparar = ColumnTransformer([
    ("num", Pipeline([
        ("imputar", SimpleImputer(strategy="median")),
        ("escalar", StandardScaler()),
    ]), ["km", "paquetes"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["zona"]),
])
modelo = Pipeline([("preparar", preparar), ("regresion", Ridge())])

busqueda = GridSearchCV(
    modelo,
    {"regresion__alpha": [0.01, 0.1, 1, 10, 100]},
    cv=5,
    scoring="neg_mean_absolute_error",
).fit(X_train, y_train)

busqueda.best_params_                     # el alpha elegido
-busqueda.best_score_                     # MAE de validación cruzada
final = busqueda.best_estimator_          # ya reentrenado con todo X_train
mean_absolute_error(y_test, final.predict(X_test))     # una sola vez, al final

# Ver los pesos con su nombre
pd.Series(final[-1].coef_, index=final[:-1].get_feature_names_out())
```

Con datos en el tiempo, cambia `cv=5` por `cv=TimeSeriesSplit(5)`.

## Cuándo falla

- **Transformar antes del pipeline "por comodidad":** se pierde toda la protección.
- **Confiar en que evita toda fuga:** no detecta columnas que contienen la respuesta (ver
  [Fuga de datos](../02-evaluacion/07-fuga-de-datos.md)).
- **Columnas que desaparecen en silencio:** `ColumnTransformer` descarta las que no menciones. Se cambia con
  `remainder="passthrough"`.
- **Guardar solo el modelo final y no el pipeline:** al predecir faltará la preparación.
- **Reportar `best_score_` como resultado definitivo:** es optimista, porque elegiste el mejor de varios.

## Resumen

1. Un pipeline une preparación y modelo en un solo objeto.
2. Al entrenar aprende; al predecir solo aplica.
3. Es la forma más segura de validar, ajustar y guardar.

## Practica

- En 5 cortes de validación cruzada, ¿cuántas medianas distintas se calculan para `km`? ¿Por qué?
- ¿Cómo se llamaría en `GridSearchCV` el parámetro `strategy` del imputador de arriba?

Ejercicio guiado: [8. Del notebook al mundo real](../../ejercicios/08-del-notebook-al-mundo-real.ipynb).
