# Mínimos cuadrados

> **Opcional.** Aquí están las cuentas por dentro. No hace falta para los ejercicios ni para el proyecto.

## En palabras simples

Tienes puntos en una gráfica y quieres la recta que mejor pasa entre ellos. "Mejor" significa que las distancias
verticales entre los puntos y la recta sean, en conjunto, lo más pequeñas posible.

## Para qué sirve

- **Predecir:** dar una distancia y obtener los minutos estimados.
- **Explicar:** decir cuántos minutos se asocian con cada kilómetro adicional.

Mínimos cuadrados es el método que encuentra esa recta con una fórmula directa, sin probar al azar.

## Cómo funciona

**El modelo.** Con una variable (regresión simple) y con varias (múltiple):

$$\hat{y} = wx + b \qquad\qquad \hat{y} = w_1x_1 + w_2x_2 + \dots + w_nx_n + b$$

- $w$ (**peso**, pendiente): cuánto cambia la predicción cuando $x$ sube 1 unidad.
- $b$ (**intercepto**): la predicción cuando todas las $x$ valen 0.

Con una variable es una recta; con dos, un plano; con más, un hiperplano. La idea es la misma.

**El costo.** Se mide con el error cuadrático medio:

$$J(w, b) = \frac{1}{m}\sum_{i=1}^{m}(y_i - \hat{y}_i)^2$$

¿Por qué al cuadrado?

- Evita que los errores positivos y negativos se cancelen.
- Castiga mucho más los errores grandes: fallar por 10 cuesta 100 veces más que fallar por 1.
- Da una curva con forma de tazón, con un solo valor mínimo y fácil de derivar.

**La solución.** Se deriva, se iguala a 0 y se despeja. Con una variable:

$$w = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} \qquad\qquad b = \bar{y} - w\bar{x}$$

El numerador mide si $x$ e $y$ se mueven juntas; el denominador, cuánto varía $x$. La recta siempre pasa por el
punto de las medias $(\bar{x}, \bar{y})$.

Con varias variables es la **ecuación normal**:

$$\theta = (X^TX)^{-1}X^Ty$$

**"Lineal" se refiere a los pesos, no a las variables.** $\hat{y} = w_1x + w_2x^2 + b$ también es regresión lineal,
aunque dibuje una curva (ver [Ingeniería de variables](../03-criterio/10-ingenieria-de-variables.md)).

## Ejemplo

Cinco pedidos, con $\bar{x} = 3$ y $\bar{y} = 20$:

| km | min | $x - \bar{x}$ | $y - \bar{y}$ | producto | $(x - \bar{x})^2$ |
|----|-----|------|------|------|------|
| 1 | 12 | −2 | −8 | 16 | 4 |
| 2 | 15 | −1 | −5 | 5 | 1 |
| 3 | 21 | 0 | 1 | 0 | 0 |
| 4 | 24 | 1 | 4 | 4 | 1 |
| 5 | 28 | 2 | 8 | 16 | 4 |
| | | | **Suma** | **41** | **10** |

$w = 41 / 10 = 4{,}1$ y $b = 20 - 4{,}1 \times 3 = 7{,}7$.

**Lectura:** hay unos 7,7 minutos fijos y cada kilómetro suma 4,1 minutos.

```python
import numpy as np
from sklearn.linear_model import LinearRegression

km = np.array([1, 2, 3, 4, 5])
minutos = np.array([12, 15, 21, 24, 28])

# A mano
w = ((km - km.mean()) * (minutos - minutos.mean())).sum() / ((km - km.mean())**2).sum()
b = minutos.mean() - w * km.mean()             # w = 4.1, b = 7.7

# Con matrices (lstsq es más estable que invertir X^T X)
X = np.column_stack([np.ones(5), km])
np.linalg.lstsq(X, minutos, rcond=None)[0]     # array([7.7, 4.1])

# Con scikit-learn: X debe tener 2 dimensiones
modelo = LinearRegression().fit(km.reshape(-1, 1), minutos)
modelo.coef_, modelo.intercept_                # (array([4.1]), 7.7)
modelo.predict([[6]])                          # array([32.3])
```

## Cuándo falla

- **La relación no es recta:** la fórmula siempre devuelve una recta, aunque no tenga sentido. Grafica primero.
- **Valores extremos:** por elevar al cuadrado, un solo punto raro puede inclinar toda la recta.
- **Columnas que se repiten:** si una es combinación exacta de otras, $X^TX$ no se puede invertir y los pesos no
  son únicos. Si es casi exacta, los pesos se vuelven inestables.
- **Extrapolar:** con datos de 1 a 5 km, predecir 100 km es inventar.
- **Más columnas que filas:** hay infinitas soluciones "perfectas" y ninguna es confiable (ver
  [Regularización](../03-criterio/11-regularizacion.md)).

## Resumen

1. El modelo es una suma ponderada de las variables más un intercepto.
2. Mínimos cuadrados elige los pesos que minimizan la suma de errores al cuadrado.
3. Tiene solución directa: no requiere iterar ni escalar.

## Practica

- Quita el último pedido (5 km) y recalcula $w$ y $b$ a mano.
- Cambia 28 por 60 y vuelve a ajustar. ¿Cuánto se movió la recta por un solo punto?

Ejercicio guiado: [La recta a mano](../../ejercicios/a-fondo/01-la-recta-a-mano.ipynb).
