# Supuestos y residuos

## En palabras simples

Los residuos son lo que el modelo **no** supo explicar. Si el modelo capturó bien el patrón, lo que sobra debe
parecer ruido sin forma. Si ves un dibujo en los residuos (una curva, un embudo, una racha), todavía queda algo
por aprender o algo está mal.

## Para qué sirve

- Saber **qué** le falta al modelo, no solo cuánto falla.
- Decidir si se puede confiar en los pesos y en los intervalos.
- Elegir la siguiente mejora con un motivo y no al azar.

## Cómo funciona

| Supuesto | Qué pide | Cómo se ve si falla | Qué hacer |
|----------|----------|---------------------|-----------|
| **Linealidad** | La relación es recta (o la hiciste recta) | Curva en residuos vs. predicción | Cuadrados, logaritmos, interacciones |
| **Independencia** | Un error no dice nada del siguiente | Rachas en residuos vs. tiempo | Variables de tiempo, valores pasados |
| **Varianza constante** (homocedasticidad) | El error es parecido en todo el rango | Embudo que se abre | Logaritmo de $y$, errores robustos |
| **Normalidad de los residuos** | Forma de campana | Colas largas en el histograma o Q-Q | Revisar extremos, transformar $y$ |
| **Sin multicolinealidad fuerte** | Las $x$ no se repiten entre sí | VIF alto, pesos con signos raros | Quitar una, combinar, Ridge |

**No todos importan siempre:**

| Tu objetivo | Los que más importan |
|-------------|----------------------|
| Predecir | Linealidad (y que los datos nuevos se parezcan a los de antes) |
| Interpretar pesos | Linealidad y poca multicolinealidad |
| Intervalos y valores p | Todos, sobre todo independencia y varianza constante |

> La normalidad se pide a los **residuos**, no a las variables. Es un error muy común.

**VIF** mide cuánto se repite una variable con las demás:

$$VIF_j = \frac{1}{1 - R_j^2}$$

$R_j^2$ es el R² de predecir la variable $j$ usando las otras. Como guía: 1 es ideal, más de 5 merece atención y más
de 10 es un problema si quieres interpretar.

**Las cuatro gráficas que conviene hacer siempre:**

1. Residuos vs. predicción → curvas y embudos.
2. Residuos vs. cada variable → qué variable está mal representada.
3. Residuos vs. tiempo u orden → rachas.
4. Histograma o Q-Q de residuos → colas y extremos.

## Ejemplo

La relación real es una curva y ajustamos una recta:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(42)
km = rng.uniform(1, 15, 300)
minutos = 5 + 0.5 * km**2 + rng.normal(0, 3, 300)

X = km.reshape(-1, 1)
recta = LinearRegression().fit(X, minutos)
recta.score(X, minutos)                          # R2 = 0.947: "parece" excelente

residuos = minutos - recta.predict(X)
tramos = pd.cut(km, [0, 5, 10, 15])
pd.Series(residuos).groupby(tramos, observed=True).mean()     # 4.2, -7.0, 2.8

plt.scatter(recta.predict(X), residuos, s=10)
plt.axhline(0, color="black")
plt.xlabel("Predicción")
plt.ylabel("Residuo")
plt.show()                                       # se ve una U
```

El R² es de 0,947 y aun así el modelo se equivoca **sistemáticamente**: se queda corto en los extremos y se pasa en
el centro. Agregando `km²`, los promedios por tramo quedan casi en 0 y el R² sube a 0,991.

```python
from statsmodels.stats.outliers_influence import variance_inflation_factor

# millas es km en otra unidad, con algo de ruido
D = np.column_stack([np.ones(300), km, km * 0.62 + rng.normal(0, 0.3, 300)])
variance_inflation_factor(D, 1)                  # muy por encima de 10
```

## Cuándo falla

- **Mirar solo el R²:** como en el ejemplo, un R² alto puede esconder un patrón.
- **Ver formas donde no hay:** con pocos datos, el ruido también dibuja cosas. Busca patrones claros.
- **Confiar en pruebas automáticas con muchos datos:** marcan como "grave" cualquier desviación mínima. La gráfica
  manda.
- **Revisar residuos solo de entrenamiento:** hazlo también en validación, donde aparecen los problemas reales.

## Resumen

1. Buenos residuos = ruido sin forma alrededor de 0.
2. Cada dibujo apunta a una solución: curva → transformar, embudo → logaritmo, racha → tiempo.
3. Qué supuestos importan depende de si quieres predecir o explicar.

## Practica

- Dibuja a mano cómo se verían los residuos con: relación en U, varianza creciente y todo en orden.
- Los residuos de los lunes son casi todos positivos. ¿Qué le falta al modelo?

Ejercicio guiado: [5. Leer residuos y crear variables](../../ejercicios/05-leer-residuos-y-crear-variables.ipynb).
