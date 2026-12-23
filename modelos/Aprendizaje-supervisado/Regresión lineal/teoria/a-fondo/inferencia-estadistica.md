# Inferencia estadística a fondo

> **Opcional.** Aquí están las cuentas por dentro. No hace falta para los ejercicios ni para el proyecto.

## En palabras simples

Tus datos son solo una muestra. Si hubieras recogido otros pedidos, los pesos serían algo distintos. La inferencia
responde: **¿cuánto podría cambiar este número?** y **¿podría ser simple casualidad?**

## Para qué sirve

- Acompañar cada peso con su margen de duda.
- Distinguir un efecto real de uno que podría ser azar.
- Dar rangos en vez de un solo número: "tardará entre 36 y 52 minutos".

Si solo te interesa predecir bien, la validación cruzada importa más. La inferencia es para **explicar**.

## Cómo funciona

**Error estándar ($SE$).** Cuánto variaría el peso entre muestras. Con una variable:

$$SE(w) = \sqrt{\frac{s^2}{\sum (x_i - \bar{x})^2}} \qquad\qquad s^2 = \frac{\sum e_i^2}{m - 2}$$

Baja con más datos, con menos ruido y con $x$ más variada.

**Intervalo de confianza del 95 %.** Aproximadamente $w \pm 2 \cdot SE(w)$ (con pocos datos, el 2 se reemplaza por un
valor mayor de la distribución t). Si **no incluye el 0**, hay evidencia de relación.

**Valor p.** Si el peso real fuera 0, ¿qué tan probable sería ver uno tan alejado de 0 como este? Por costumbre, menos
de 0,05 se llama "significativo".

| El valor p **no** es... | Porque... |
|-------------------------|-----------|
| La probabilidad de que no haya efecto | Se calcula *suponiendo* que no lo hay |
| El tamaño del efecto | Con muchos datos, un efecto ridículo da p ≈ 0 |
| Prueba de causa | Solo habla de asociación |

**Dos intervalos que se confunden:**

| Intervalo | Pregunta | Ancho |
|-----------|----------|-------|
| De **confianza** | ¿Cuánto tardan **en promedio** los pedidos así? | Estrecho |
| De **predicción** | ¿Cuánto tardará **este** pedido? | Ancho: suma la variación de cada caso |

Si prometes una hora a un cliente, necesitas el de predicción.

**Prueba F:** indica si el conjunto de variables explica algo, frente a no usar ninguna.

## Ejemplo

Con los 5 pedidos: $s^2 = 1{,}9 / 3 = 0{,}633$ y $SE(w) = \sqrt{0{,}633 / 10} = 0{,}252$. Con solo 3 grados de libertad
el multiplicador es 3,18, no 2:

$$4{,}1 \pm 3{,}18 \times 0{,}252 = [3{,}30;\ 4{,}90]$$

scikit-learn no calcula nada de esto. Para inferencia se usa **statsmodels**:

```python
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

rng = np.random.default_rng(42)
n = 300
df = pd.DataFrame({
    "km": rng.uniform(1, 15, n),
    "paquetes": rng.integers(1, 8, n),
    "lluvia": rng.integers(0, 2, n),
    "color_moto": rng.integers(0, 2, n),        # no influye en nada
})
df["minutos"] = 8 + 3 * df["km"] + 2 * df["paquetes"] + 6 * df["lluvia"] + rng.normal(0, 4, n)

modelo = smf.ols("minutos ~ km + paquetes + lluvia + color_moto", data=df).fit()
print(modelo.summary())
```

| | coef | std err | P>\|t\| | [0.025 | 0.975] | Lectura |
|---|---|---|---|---|---|---|
| `km` | 2,92 | 0,06 | 0,000 | 2,81 | 3,04 | Efecto claro y preciso |
| `paquetes` | 2,02 | 0,11 | 0,000 | 1,80 | 2,24 | Efecto claro |
| `lluvia` | 5,85 | 0,47 | 0,000 | 4,93 | 6,76 | Efecto claro, algo menos preciso |
| `color_moto` | −0,21 | 0,47 | 0,650 | −1,13 | 0,71 | Incluye el 0: no hay evidencia |

```python
nuevo = pd.DataFrame({"km": [8], "paquetes": [3], "lluvia": [1], "color_moto": [0]})
modelo.get_prediction(nuevo).summary_frame(alpha=0.05)
# media 44.0 | confianza: 43.2 a 44.8 | predicción: 36.0 a 51.9
```

El promedio de esos pedidos se conoce con precisión de ±1 minuto; un pedido concreto, con ±8.

## Cuándo falla

- **Los supuestos no se cumplen:** con varianza no constante, los errores estándar están mal. Alternativa:
  `fit(cov_type="HC3")`. Con datos en el tiempo, `cov_type="HAC", cov_kwds={"maxlags": 7}`.
- **Probar muchas variables:** con 100 variables de puro ruido, unas 5 saldrán "significativas" por azar.
- **Elegir variables y calcular el valor p con los mismos datos:** salen demasiado optimistas.
- **Multicolinealidad:** infla los errores; dos variables útiles pueden parecer no significativas.
- **"No significativo" no es "no hay efecto":** puede que falten datos.

## Resumen

1. Un peso sin su intervalo es media respuesta.
2. El valor p no mide importancia ni causa; mira el tamaño del efecto.
3. Para un caso individual usa el intervalo de predicción, que es mucho más ancho.

## Practica

- Un peso tiene intervalo [−0,5; 8]. ¿Qué puedes concluir y qué no?
- p = 0,0001 con un efecto de 2 segundos por pedido. ¿Es significativo? ¿Es importante?

Ejercicio guiado: [7. Explicar el modelo](../../ejercicios/07-explicar-el-modelo.ipynb).
