# Cómo aprende el modelo

## En palabras simples

Estás en una montaña con niebla y quieres bajar. No ves el valle, pero sientes hacia dónde se inclina el suelo. Das un
paso cuesta abajo y repites hasta que el suelo queda plano. Muchos modelos aprenden así: la altura es el **error** y cada
paso ajusta un poco los pesos. Se llama **descenso del gradiente**.

## Para qué sirve

`LinearRegression` no lo necesita: tiene una solución directa. Pero así se entrenan las redes neuronales, y saberlo te
ayuda a entender qué pasa cuando un entrenamiento sale mal.

## Cómo funciona

Quédate con tres ideas:

**1. Aprender es bajar el error paso a paso.** El modelo prueba, mide cuánto falla, ajusta y repite.

**2. El tamaño del paso importa.** Se llama **tasa de aprendizaje** y la eliges tú:

| Tasa | Qué pasa | Cómo se ve el error |
|------|----------|---------------------|
| Muy pequeña | Avanza, pero tarda muchísimo | Baja muy lento |
| Adecuada | Llega al mínimo | Baja rápido y se aplana |
| Muy grande | Se pasa de largo y rebota | **Sube** o aparece `nan` |

**3. Escalar ayuda.** Si una variable va de 1 a 15 y otra de 100 a 20.000, ningún tamaño de paso les sirve a las dos.
`StandardScaler` las deja en rangos parecidos.

| Modelo de scikit-learn | ¿Cómo aprende? | ¿Hay que escalar? |
|------------------------|----------------|-------------------|
| `LinearRegression` | Solución directa | No |
| `Ridge`, `Lasso` | Penalizan los pesos grandes | Sí ([por qué](../03-criterio/11-regularizacion.md)) |
| `SGDRegressor`, redes neuronales | Descenso del gradiente | Sí |
| Árboles, random forest, boosting de árboles | Haciendo preguntas de sí o no | No |

## Ejemplo

Los mismos datos, con y sin escalar:

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, SGDRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
n = 300
X = pd.DataFrame({"km": rng.uniform(1, 15, n), "peso_g": rng.uniform(100, 20000, n)})
y = 8 + 3 * X["km"] + 0.0005 * X["peso_g"] + rng.normal(0, 4, n)

modelos = {
    "directo": LinearRegression(),
    "gradiente sin escalar": SGDRegressor(random_state=42),
    "gradiente escalado": make_pipeline(StandardScaler(), SGDRegressor(random_state=42)),
}
for nombre, modelo in modelos.items():
    print(nombre, mean_absolute_error(y, modelo.fit(X, y).predict(X)))
```

| Modelo | Error medio (minutos) |
|--------|-----------------------|
| Directo | 3,27 |
| Gradiente sin escalar | más de 10.000.000.000.000.000 |
| Gradiente escalado | 3,27 |

Mismo algoritmo y mismos datos: escalar fue la diferencia entre explotar y llegar al mismo resultado que la solución
directa.

## Cuándo falla

- **El error sube o sale `nan`:** tasa muy grande o variables sin escalar.
- **`ConvergenceWarning`:** se acabaron los pasos antes de llegar. Escala o aumenta `max_iter`.
- **Creer que llegar al mínimo es tener un buen modelo:** solo significa que aprendió bien **esos** datos.

## Resumen

1. Entrenar es reducir el error; muchos modelos lo hacen paso a paso.
2. La tasa de aprendizaje decide si llega, tarda demasiado o explota.
3. Si el modelo usa gradiente o penaliza pesos, escala.

## Practica

- El error de un entrenamiento va 50, 80, 200, 1.500... ¿Qué dos cosas revisas primero?
- ¿Por qué escalar no cambia las predicciones de `LinearRegression`, pero sí las de `SGDRegressor`?

Ejercicio guiado: [2. Tu primer modelo](../../ejercicios/02-tu-primer-modelo.ipynb), paso 5.

¿Quieres programarlo desde cero? Está en [Descenso del gradiente](../a-fondo/descenso-del-gradiente.md) (opcional).
