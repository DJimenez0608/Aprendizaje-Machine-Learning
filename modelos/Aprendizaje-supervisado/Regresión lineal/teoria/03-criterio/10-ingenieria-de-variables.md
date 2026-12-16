# Ingeniería de variables

## En palabras simples

La regresión lineal solo traza rectas. Si la realidad es curva, cíclica o depende de combinaciones, el modelo no lo
va a descubrir solo: tienes que darle columnas donde la relación **sí** sea recta.

## Para qué sirve

Es donde más se gana con un modelo lineal. Permite capturar relaciones complejas sin perder la simplicidad ni la
posibilidad de explicar.

## Cómo funciona

| Veo en los datos... | Creo... | Ejemplo |
|---------------------|---------|---------|
| Una curva (sube y luego baja) | Potencias: $x$, $x^2$ | Consumo de energía según la temperatura |
| Crecimiento que se frena | $\log(x)$ | Precio según el área |
| $y$ con cola larga o error que crece | $\log(y)$ | Ingresos, precios |
| El efecto de una depende de otra | Interacción: $x_1 \times x_2$ | El tráfico pesa más en rutas largas |
| Cambio brusco desde un punto | Indicador 0/1 | `es_hora_pico` |
| Algo que se repite (hora, mes) | One-hot o seno y coseno | Demanda por hora |
| Hoy se parece a ayer | Retraso (*lag*) o media móvil | `ventas_ayer`, `media_7_dias` |
| Tendencia con los años | Contador de tiempo | `dias_desde_inicio` |
| Una relación con sentido propio | Proporciones, diferencias | `paquetes / km` |

**Variables cíclicas.** Para el modelo, las 23 h y las 0 h están lejísimos (23 contra 0), aunque estén a una hora. Con
seno y coseno se ponen en un círculo:

$$\text{hora\_sen} = \sin\left(\frac{2\pi \cdot hora}{24}\right) \qquad \text{hora\_cos} = \cos\left(\frac{2\pi \cdot hora}{24}\right)$$

Siempre van **las dos juntas**. Con pocas categorías y datos suficientes (7 días), one-hot es más simple y flexible.

**Retrasos.** Al crearlos con `shift`, los datos deben estar ordenados por fecha, y solo valen los que ya conoces al
predecir. Una media móvil debe **excluir** el valor que quieres predecir: `y.shift(1).rolling(7).mean()`.

**Si transformas $y$**, recuerda volver a las unidades originales antes de medir: si entrenaste con `np.log1p(y)`,
deshaz con `np.expm1(pred)`. `TransformedTargetRegressor` lo hace solo.

**Proceso recomendado:** mira los residuos → propón **una** variable con un motivo → valida → consérvala solo si
mejora.

## Ejemplo

El tráfico casi no importa en rutas cortas, pero mucho en las largas:

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score

rng = np.random.default_rng(42)
n = 400
df = pd.DataFrame({"km": rng.uniform(1, 15, n), "trafico": rng.integers(0, 2, n)})
y = 10 + 2 * df["km"] + 3 * df["km"] * df["trafico"] + rng.normal(0, 3, n)

def mae_cv(X):
    return -cross_val_score(LinearRegression(), X, y, cv=5, scoring="neg_mean_absolute_error").mean()

mae_cv(df)                                                      # 5.65
df["km_x_trafico"] = df["km"] * df["trafico"]
mae_cv(df)                                                      # 2.45

LinearRegression().fit(df, y).coef_                             # [1.99, -0.03, 3.01]
```

Una sola columna redujo el error a menos de la mitad. **Lectura:** sin tráfico cada km cuesta 2 minutos; con tráfico,
$2 + 3 = 5$ minutos.

```python
ventas = pd.Series([10, 12, 11, 15, 14])
ventas.shift(1)                          # ayer: [NaN, 10, 12, 11, 15]
ventas.shift(1).rolling(3).mean()        # media de los 3 días previos, sin incluir hoy
```

## Cuándo falla

- **Crear de todo "por si acaso":** 20 variables con polinomio de grado 3 son 1.770 columnas. Sobreajuste asegurado.
- **Polinomios fuera de rango:** $x^2$ y $x^3$ se disparan al extrapolar.
- **Interacción sin sus partes:** si incluyes $x_1 \times x_2$, deja también $x_1$ y $x_2$.
- **Fuga con retrasos o medias móviles:** incluir el día que se quiere predecir.
- **Logaritmo de 0 o negativos:** usa `np.log1p` si hay ceros; con negativos no aplica.

## Resumen

1. El modelo es lineal en los pesos: las curvas las pones tú en las columnas.
2. Los residuos dicen qué variable crear.
3. Una a la vez, con motivo y validando.

## Practica

- La demanda de helados sube con la temperatura, pero a más de 38 °C baja porque nadie sale. ¿Qué columnas crearías?
- ¿Por qué `y.rolling(7).mean()` tiene fuga y `y.shift(1).rolling(7).mean()` no?

Ejercicio guiado: [6. Leer residuos y crear variables](../../ejercicios/06-leer-residuos-y-crear-variables.ipynb).
