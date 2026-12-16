# Métricas

## En palabras simples

Una métrica resume en un número qué tan lejos quedan las predicciones de la realidad. No hay una "mejor": cada una
responde una pregunta distinta, y la elección depende de cuánto te duelen los errores grandes.

## Para qué sirve

- Comparar modelos entre sí y contra la línea base.
- Comunicar el error en unidades que alguien entienda ("falla por 5 minutos").
- Decidir si el modelo es suficientemente bueno para usarse.

## Cómo funciona

| Métrica | Fórmula | Unidades | Pregunta que responde |
|---------|---------|----------|-----------------------|
| MAE | $\frac{1}{m}\sum \lvert y_i - \hat{y}_i \rvert$ | Las de $y$ | ¿Por cuánto fallo en promedio? |
| MSE | $\frac{1}{m}\sum (y_i - \hat{y}_i)^2$ | Las de $y$ al cuadrado | Lo que se minimiza al entrenar; difícil de leer |
| RMSE | $\sqrt{MSE}$ | Las de $y$ | Como MAE, pero castiga los errores grandes |
| MAPE | $\frac{100}{m}\sum \left\lvert \frac{y_i - \hat{y}_i}{y_i} \right\rvert$ | % | ¿Por qué porcentaje fallo? |
| R² | $1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ | Sin unidades | ¿Cuánto mejoro frente a predecir la media? |

**Cómo leer R²:** 1 es perfecto, 0 es igual que predecir siempre la media y **negativo es peor que la media**. No es
un porcentaje de aciertos.

**MAE o RMSE:** RMSE siempre es mayor o igual que MAE. Si es mucho mayor, hay algunos errores enormes:

| Errores | MAE | RMSE |
|---------|-----|------|
| 2, −2, 2, −2, 2 | 2,0 | 2,0 |
| 2, −2, 2, −2, 30 | 7,6 | 13,5 |

**Cuál elegir:**

- Cada minuto de error cuesta lo mismo → **MAE**.
- Un error de 30 es mucho peor que tres de 10 → **RMSE**.
- Quieres saber cuánta variación explica el modelo → **R²**, como complemento.

**El sesgo también importa.** La media de $(y_i - \hat{y}_i)$ dice si el modelo se queda corto (positiva) o se pasa
(negativa) de forma sistemática. MAE no lo muestra.

**La línea base.** Un MAE de 5 no es bueno ni malo hasta compararlo:

$$\text{mejora} = 1 - \frac{MAE_{modelo}}{MAE_{base}}$$

Líneas base habituales: la media, la mediana o, con datos en el tiempo, **el último valor conocido**.

## Ejemplo

Con los 5 pedidos y el modelo $\hat{y} = 4{,}1x + 7{,}7$:

```python
import numpy as np
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error

real = np.array([12, 15, 21, 24, 28])
pred = np.array([11.8, 15.9, 20.0, 24.1, 28.2])

mean_absolute_error(real, pred)            # 0.48 minutos
root_mean_squared_error(real, pred)        # 0.62 minutos
r2_score(real, pred)                       # 0.989

base = np.full(5, real.mean())             # predecir siempre 20
mean_absolute_error(real, base)            # 5.2 minutos
r2_score(real, base)                       # 0.0
1 - 0.48 / 5.2                             # 0.91 -> 91 % menos error que la base
```

R² a mano: $1 - 1{,}9 / 170 = 0{,}989$.

> Estos números son sobre los **mismos** datos de entrenamiento, así que son optimistas. Los que valen son los de
> datos no vistos.

## Cuándo falla

- **R² alto no significa buen modelo:** puede haber fuga, sobreajuste o una curva mal ajustada (ver
  [Supuestos y residuos](../03-criterio/08-supuestos-y-residuos.md)).
- **R² de entrenamiento nunca baja al agregar variables**, aunque sean ruido. Compara siempre con datos no vistos.
- **MAPE explota cuando $y$ está cerca de 0** y no existe si vale 0.
- **Comparar R² entre conjuntos distintos engaña:** depende de cuánto varía $y$ en cada uno.
- **Un promedio esconde grupos:** un MAE de 4 puede ser 2 con sol y 15 con lluvia. Mide también por segmento.

## Resumen

1. MAE para comunicar, RMSE si los errores grandes duelen más, R² como complemento.
2. Ninguna métrica significa nada sin una línea base.
3. Mide con datos no vistos y mira el error por segmentos.

## Practica

- Predicciones de un modelo: fallos de 1, 1, 1 y 9 minutos. Otro: 4, 4, 4 y 4. Calcula MAE y RMSE de ambos. ¿Cuál
  elegirías para prometer horas de llegada?
- ¿Cómo puede un R² ser negativo?

Ejercicio guiado: [5. Medir y validar](../../ejercicios/05-medir-y-validar.ipynb).
