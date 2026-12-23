# Regularización

## En palabras simples

Es ponerle un precio a la complejidad. El modelo ya no busca solo equivocarse poco, sino equivocarse poco **con pesos
pequeños**. Así no puede usar pesos enormes para perseguir el ruido.

## Para qué sirve

- Reducir el sobreajuste cuando hay muchas variables o pocos datos.
- Estabilizar los pesos cuando hay variables muy correlacionadas.
- Con Lasso, descartar variables automáticamente.

## Cómo funciona

Al costo de siempre se le suma un castigo por el tamaño de los pesos:

| Modelo | Costo | Efecto en los pesos |
|--------|-------|---------------------|
| **Ridge** (L2) | $error + \alpha \sum w_j^2$ | Los encoge todos; casi nunca llegan a 0 |
| **Lasso** (L1) | $error + \alpha \sum \lvert w_j \rvert$ | Lleva algunos **exactamente a 0** |
| **ElasticNet** | Mezcla de ambos | Punto intermedio |

$\alpha$ es un hiperparámetro (no es la tasa de aprendizaje, aunque compartan letra):

- $\alpha = 0$ → regresión lineal normal.
- $\alpha$ grande → todos los pesos cerca de 0: el modelo predice casi la media (subajuste).
- Se elige con validación cruzada, probando valores en escala logarítmica: 0,001, 0,01, 0,1, 1, 10...

**Hay que escalar, sin excepción.** El castigo mira el tamaño del peso, y ese tamaño depende de las unidades. Sin
escalar, castigarías más a una variable solo por estar en kilómetros y no en metros. El intercepto no se castiga.

**Cuál usar:**

| Situación | Opción |
|-----------|--------|
| Punto de partida, o casi todas las variables aportan | Ridge |
| Sospechas que muchas sobran y quieres un modelo corto | Lasso |
| Grupos de variables correlacionadas y quieres selección | ElasticNet |
| Pocas variables, muchos datos y sin sobreajuste | Ninguna: no hará diferencia |

## Ejemplo

80 pedidos con 33 variables: `km`, `millas` (repetida), `paquetes` y 30 columnas de puro ruido.

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LassoCV, LinearRegression, RidgeCV
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
n = 80
km = rng.uniform(1, 15, n)
X = pd.DataFrame({
    "km": km,
    "millas": km * 0.62 + rng.normal(0, 0.1, n),
    "paquetes": rng.integers(1, 8, n),
})
for i in range(30):
    X[f"ruido_{i}"] = rng.normal(size=n)
y = 8 + 3 * km + 2 * X["paquetes"] + rng.normal(0, 4, n)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

alfas = np.logspace(-3, 3, 50)
for modelo in (LinearRegression(), RidgeCV(alphas=alfas), LassoCV(alphas=alfas, cv=5, max_iter=50_000)):
    p = make_pipeline(StandardScaler(), modelo).fit(X_train, y_train)
    pesos = p[-1].coef_
    print(mean_absolute_error(y_test, p.predict(X_test)), pesos[:3], (pesos != 0).sum())
```

| Modelo | MAE en prueba | `km` | `millas` | `paquetes` | Variables usadas |
|--------|------|------|------|------|------|
| Lineal | 4,61 | **−4,68** | 16,56 | 4,33 | 33 |
| Ridge | 4,04 | 4,96 | 5,03 | 3,35 | 33 |
| Lasso | **3,12** | 0 | 10,51 | 4,16 | 8 |

- El lineal dice que más km **reducen** el tiempo: absurdo, por la multicolinealidad.
- Ridge **reparte** el efecto entre `km` y `millas`.
- Lasso **elige una** y elimina casi todo el ruido. Eligió `millas`, no `km`: da igual, son la misma información.

## Cuándo falla

- **Olvidar escalar:** el castigo queda repartido de forma arbitraria.
- **Leer la selección de Lasso como verdad:** entre variables parecidas elige casi al azar; con otra muestra puede
  cambiar. Que un peso sea 0 no prueba que la variable no importe.
- **Interpretar los pesos como efectos puros:** están encogidos a propósito.
- **Esperar que arregle todo:** no corrige relaciones curvas, fuga ni malos datos.
- **El mejor $\alpha$ queda en el borde del rango probado:** amplía el rango.

## Resumen

1. Regularizar = error + castigo por pesos grandes.
2. Ridge encoge, Lasso elimina, y ambos exigen escalar.
3. $\alpha$ se elige con validación cruzada, nunca con la prueba.

## Practica

- Con $\alpha$ enorme, ¿qué predice Ridge para cualquier pedido?
- Tienes 5 variables, 100.000 filas y errores iguales en entrenamiento y validación. ¿Ayudará regularizar? ¿Por qué?

Ejercicio guiado: [6. Regularización](../../ejercicios/06-regularizacion.ipynb).
