# Inferencia estadística

## En palabras simples

Tus datos son solo una muestra. Con otros pedidos, los pesos serían algo distintos. La inferencia responde: **¿cuánto
podría cambiar este número?** y **¿podría ser casualidad?**

## Para qué sirve

- Dar rangos en vez de un solo número: "tardará entre 36 y 52 minutos".
- Distinguir un efecto claro de uno que podría ser azar.

Si solo te interesa predecir bien, importa más la validación cruzada. Esto es para **explicar**.

## Cómo funciona

scikit-learn no lo calcula; se usa **statsmodels**. De toda su tabla, basta con leer tres columnas:

| Columna | Qué es | Cómo se lee |
|---------|--------|-------------|
| `coef` | El peso | Cuánto cambia la predicción por unidad |
| `[0.025` y `0.975]` | Intervalo de confianza del 95 % | Si **incluye el 0**, no hay evidencia clara de relación |
| `P>\|t\|` | Valor p | Si es menor que 0,05, por costumbre se llama "significativo" |

El intervalo dice más que el valor p, porque también muestra el **tamaño** del efecto.

**Dos intervalos que se confunden:**

| Intervalo | Pregunta | Ancho |
|-----------|----------|-------|
| De **confianza** | ¿Cuánto tardan **en promedio** los pedidos así? | Estrecho |
| De **predicción** | ¿Cuánto tardará **este** pedido? | Ancho |

Si le prometes una hora a un cliente, necesitas el de predicción.

## Ejemplo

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

| | coef | [0.025 | 0.975] | Lectura |
|---|---|---|---|---|
| `km` | 2,92 | 2,81 | 3,04 | Efecto claro y preciso |
| `lluvia` | 5,85 | 4,93 | 6,76 | Efecto claro, algo menos preciso |
| `color_moto` | −0,21 | −1,13 | 0,71 | Incluye el 0: no hay evidencia |

```python
nuevo = pd.DataFrame({"km": [8], "paquetes": [3], "lluvia": [1], "color_moto": [0]})
modelo.get_prediction(nuevo).summary_frame(alpha=0.05)
# media 44.0 | confianza: 43.2 a 44.8 | predicción: 36.0 a 51.9
```

## Cuándo falla

- **"No significativo" no es "no hay efecto":** puede que falten datos o que la relación no sea recta.
- **"Significativo" no es "importante":** con muchos datos, un efecto ridículo también lo es.
- **Probar muchas variables:** de 100 columnas de puro ruido, unas 5 saldrán "significativas" por azar.
- **Nada de esto prueba causa:** solo habla de asociación.
- **Si los residuos tienen forma de embudo o rachas**, los intervalos no son confiables (ver
  [Supuestos y residuos](08-supuestos-y-residuos.md)).

## Resumen

1. Acompaña cada peso con su intervalo.
2. Mira el tamaño del efecto, no solo si es "significativo".
3. Para un caso individual, usa el intervalo de predicción.

## Practica

- Un peso tiene intervalo [−0,5; 8]. ¿Qué puedes concluir y qué no?
- Un efecto de 2 segundos por pedido tiene p = 0,0001. ¿Es significativo? ¿Es importante?

Ejercicio guiado: [7. Explicar el modelo](../../ejercicios/07-explicar-el-modelo.ipynb).

Las fórmulas y los casos especiales están en [Inferencia a fondo](../a-fondo/inferencia-estadistica.md) (opcional).
