# Matemáticas de apoyo

> **Opcional.** Aquí están las cuentas por dentro. No hace falta para los ejercicios ni para el proyecto.

## En palabras simples

Para calcular una regresión lineal por tu cuenta solo hacen falta tres ideas: **sumar muchas cosas** (sumatoria), **saber hacia
dónde baja una curva** (derivada) y **hacer muchas cuentas de una vez** (matrices).

Lo general (producto punto, media, varianza, correlación) ya está en
[Fundamentos: Matemáticas](../../../../../fundamentos/01-matematicas.md). Aquí va solo lo específico de este modelo.

## Para qué sirve

Para leer las fórmulas de esta carpeta sin memorizarlas. Si entiendes qué hace cada símbolo, puedes
programarlas tú mismo.

## Cómo funciona

**Símbolos que se usan en toda la carpeta:**

| Símbolo | Significado | En el ejemplo de entregas |
|---------|-------------|---------------------------|
| $m$ | Cantidad de ejemplos (filas) | 5 pedidos |
| $n$ | Cantidad de variables (columnas) | 1 (los km) |
| $x_i$, $y_i$ | Variable y valor real del ejemplo $i$ | 3 km, 21 min |
| $\hat{y}_i$ | Predicción ("y gorro") | 20 min |
| $w$, $b$ | Peso (pendiente) e intercepto: lo que se aprende | 4,1 y 7,7 |
| $e_i = y_i - \hat{y}_i$ | Residuo: cuánto falló | 1 min |
| $J$ | Costo: qué tan mal va el modelo en total | 0,38 |

**1. Sumatoria.** $\sum_{i=1}^{m} e_i^2$ significa "eleva cada residuo al cuadrado y súmalos todos". En código es
`(e**2).sum()`.

**2. Derivada.** Dice cuánto cambia el resultado si muevo un poco una entrada. En el punto más bajo de una curva
suave, la derivada vale **0**. Esa es toda la idea detrás de encontrar el mejor modelo.

| Función | Derivada |
|---------|----------|
| $w^2$ | $2w$ |
| $5w$ | $5$ |
| Una constante | $0$ |
| $(wx - y)^2$ respecto a $w$ | $2(wx - y) \cdot x$ (regla de la cadena) |

**3. Derivada parcial.** Con varios parámetros, se deriva respecto a uno y los demás se tratan como constantes.
$\frac{\partial J}{\partial w}$ se lee "cuánto cambia $J$ si solo muevo $w$". Todas juntas forman el **gradiente**.

**4. Forma matricial.** En vez de calcular cada predicción por separado:

$$\hat{y} = X\theta$$

Donde $\theta$ contiene el intercepto y los pesos, y $X$ lleva una **columna de unos** para que $b$ se sume en
todas las filas. Las formas deben cuadrar: `(m, n+1) @ (n+1,) → (m,)`.

## Ejemplo

```python
import numpy as np

km = np.array([1, 2, 3, 4, 5])
minutos = np.array([12, 15, 21, 24, 28])

X = np.column_stack([np.ones(5), km])    # columna de unos + km
X.shape                                  # (5, 2)

theta = np.array([7.7, 4.1])             # [b, w]
X @ theta                                # array([11.8, 15.9, 20. , 24.1, 28.2])

e = minutos - X @ theta                  # residuos: [0.2, -0.9, 1.0, -0.1, -0.2]
(e**2).sum()                             # suma de cuadrados -> 1.9
```

La primera fila, a mano: $1 \times 7{,}7 + 1 \times 4{,}1 = 11{,}8$.

## Cuándo falla

- **Formas que no coinciden:** si `y` es `(m, 1)` y la predicción es `(m,)`, NumPy no da error: hace broadcasting
  y devuelve una matriz `(m, m)`. Revisa siempre `.shape`.
- **Olvidar la columna de unos:** la recta queda obligada a pasar por el origen (0 km = 0 minutos).
- **Confundir `*` con `@`:** el primero multiplica elemento a elemento; el segundo es producto matricial.

## Resumen

1. La regresión lineal busca los parámetros que hacen mínima una suma de errores al cuadrado.
2. En el mínimo, las derivadas valen 0.
3. $X\theta$ calcula todas las predicciones de una vez.

## Practica

- Calcula a mano la predicción y el residuo de la tercera fila.
- ¿Cuál es la derivada de $(w - 3)^2$? ¿Para qué valor de $w$ es 0?

Ejercicios guiados: [La recta a mano](../../ejercicios/a-fondo/01-la-recta-a-mano.ipynb) · [Descenso del gradiente](../../ejercicios/a-fondo/02-descenso-del-gradiente.ipynb).
