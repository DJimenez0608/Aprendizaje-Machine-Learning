# Descenso del gradiente

> **Opcional.** Aquí están las cuentas por dentro. No hace falta para los ejercicios ni para el proyecto.

## En palabras simples

Estás en una montaña con niebla y quieres bajar. No ves el valle, pero sientes hacia dónde se inclina el suelo.
Das un paso cuesta abajo, vuelves a sentir la inclinación y repites hasta que el suelo queda plano.

La montaña es el costo, tu posición son los parámetros y el tamaño del paso es la **tasa de aprendizaje**.

## Para qué sirve

Regresión lineal ya tiene solución directa, así que aquí no es imprescindible. Vale la pena aprenderlo porque:

- Funciona cuando hay tantas filas o columnas que la solución directa es muy costosa.
- Es la base para entrenar regresión logística y redes neuronales, que **no** tienen fórmula directa.

| | Mínimos cuadrados | Descenso del gradiente |
|---|---|---|
| Cómo llega | Una fórmula | Muchos pasos pequeños |
| Hiperparámetros | Ninguno | Tasa de aprendizaje, iteraciones |
| ¿Escalar? | No hace falta | Sí, casi siempre |
| Muchísimos datos | Costoso | Se adapta bien |
| En scikit-learn | `LinearRegression` | `SGDRegressor` |

## Cómo funciona

1. Empieza con $w = 0$ y $b = 0$.
2. Calcula las predicciones y los errores $(\hat{y}_i - y_i)$.
3. Calcula el gradiente:

$$\frac{\partial J}{\partial w} = \frac{2}{m}\sum_{i=1}^{m}(\hat{y}_i - y_i)\,x_i \qquad\qquad \frac{\partial J}{\partial b} = \frac{2}{m}\sum_{i=1}^{m}(\hat{y}_i - y_i)$$

4. Da un paso en sentido contrario, actualizando los dos a la vez:

$$w := w - \alpha \frac{\partial J}{\partial w} \qquad\qquad b := b - \alpha \frac{\partial J}{\partial b}$$

5. Repite hasta que el costo casi no baje.

**La tasa de aprendizaje $\alpha$** es lo más delicado:

| $\alpha$ | Qué pasa | Cómo se ve el costo |
|----------|----------|---------------------|
| Muy pequeña | Avanza, pero tarda muchísimo | Baja muy lento |
| Adecuada | Converge | Baja rápido y se aplana |
| Muy grande | Se pasa del mínimo y rebota cada vez más lejos | **Sube** |

**Variantes** según cuántos datos usa cada paso: todos (*batch*), uno (*estocástico*, SGD) o un grupo pequeño
(*mini-batch*, la más usada en la práctica).

En regresión lineal el costo tiene forma de tazón: hay un solo mínimo y, si $\alpha$ es adecuada, se llega a él.

## Ejemplo

Primer paso a mano, con los mismos 5 pedidos, $w = b = 0$ y $\alpha = 0{,}01$. Todas las predicciones son 0, así que:

- $\frac{\partial J}{\partial w} = \frac{2}{5}(-12 - 30 - 63 - 96 - 140) = -136{,}4$, entonces $w = 0 + 1{,}364 = 1{,}364$
- $\frac{\partial J}{\partial b} = \frac{2}{5}(-100) = -40$, entonces $b = 0 + 0{,}4 = 0{,}4$

```python
import numpy as np

km = np.array([1, 2, 3, 4, 5])
minutos = np.array([12, 15, 21, 24, 28])

def entrenar(alfa, pasos):
    w, b, costos = 0.0, 0.0, []
    for _ in range(pasos):
        error = (w * km + b) - minutos
        grad_w = 2 * (error * km).mean()
        grad_b = 2 * error.mean()
        w -= alfa * grad_w
        b -= alfa * grad_b
        costos.append(((w * km + b - minutos)**2).mean())
    return w, b, costos

w, b, costos = entrenar(alfa=0.05, pasos=1000)     # w ≈ 4.1, b ≈ 7.7
w, b, costos = entrenar(alfa=0.1, pasos=10)        # diverge: w ≈ -126
```

| Pasos con $\alpha = 0{,}01$ | $w$ | $b$ | Costo |
|-------|------|------|-------|
| 1 | 1,364 | 0,400 | 255,8 |
| 10 | 5,343 | 1,699 | 8,63 |
| 100 | 5,304 | 3,355 | 3,82 |
| 1.000 | 4,157 | 7,494 | 0,39 |
| 5.000 | 4,100 | 7,700 | 0,38 |

Llega al mismo resultado que mínimos cuadrados. Fíjate en que el costo baja rápido al inicio y muy lento al final.

## Cuándo falla

- **Variables sin escalar:** si una va de 0 a 1 y otra de 0 a 100.000, el tazón se vuelve un valle alargado y el
  descenso avanza en zigzag o diverge. Escala primero.
- **Tasa muy grande:** el costo sube o aparece `nan`. Divídela entre 10.
- **Parar antes de tiempo:** grafica el costo por iteración; si todavía baja, no ha terminado.
- **Actualizar $w$ y usar el nuevo valor para calcular el gradiente de $b$:** calcula ambos gradientes primero.

## Resumen

1. Es dar pasos en la dirección en que el costo baja más rápido.
2. La tasa de aprendizaje decide si converge, tarda demasiado o diverge.
3. Escala las variables y grafica siempre la curva de costo.

## Practica

- Calcula a mano el segundo paso con $\alpha = 0{,}01$. Debe dar $w \approx 2{,}404$ y $b \approx 0{,}710$.
- Encuentra probando la $\alpha$ más grande que todavía converge con estos datos.

Ejercicio guiado: [Descenso del gradiente](../../ejercicios/a-fondo/02-descenso-del-gradiente.ipynb).
