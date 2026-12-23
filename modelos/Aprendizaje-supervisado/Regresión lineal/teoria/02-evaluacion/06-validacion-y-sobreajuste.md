# Validación y sobreajuste

## En palabras simples

Un estudiante que memoriza las respuestas del examen anterior saca 10 en ese examen y reprueba el siguiente. Un
modelo **sobreajustado** hace lo mismo: memoriza los datos, incluido el ruido, y falla con casos nuevos.

Validar es ponerle un examen que no ha visto.

## Para qué sirve

- Estimar cómo le irá al modelo en la vida real.
- Elegir entre modelos e hiperparámetros sin hacerse trampa.
- Saber si falta complejidad o si sobra.

## Cómo funciona

| | Subajuste | Buen ajuste | Sobreajuste |
|---|---|---|---|
| Qué pasa | Demasiado simple | Captura el patrón | Memoriza el ruido |
| Error en entrenamiento | Alto | Bajo | Muy bajo |
| Error en validación | Alto | Bajo | Alto |
| Qué hacer | Mejores variables, más complejidad | Nada | Menos variables, regularizar, más datos |

**Sesgo y varianza** son los nombres técnicos: *sesgo* es equivocarse por ser demasiado simple; *varianza* es
cambiar mucho según qué datos tocaron en el entrenamiento. Bajar uno suele subir el otro.

**Los tres conjuntos:** entrenamiento (aprender), validación (elegir) y prueba (evaluar **una sola vez**, al final).
Si tomas decisiones mirando la prueba, deja de ser una prueba.

**Validación cruzada (k-fold).** Una sola validación depende de la suerte del corte. En su lugar:

1. Divide el entrenamiento en $k$ partes (5 es habitual).
2. Entrena con $k - 1$ y valida con la que sobra.
3. Repite $k$ veces, cambiando la parte que valida.
4. Reporta el promedio y la variación entre partes.

**Con datos en el tiempo no se mezcla al azar.** Si validas un martes habiendo entrenado con el miércoles, estás
usando el futuro. `TimeSeriesSplit` siempre entrena con el pasado y valida con lo que sigue:

```
Corte 1: [entreno][valido]
Corte 2: [entreno........][valido]
Corte 3: [entreno.................][valido]
```

| Datos | Validador |
|-------|-----------|
| Filas independientes | `KFold(shuffle=True)` |
| Ordenados en el tiempo | `TimeSeriesSplit` |
| Varias filas por persona o grupo | `GroupKFold` |

## Ejemplo

El patrón real es una curva suave (grado 2). ¿Qué pasa al aumentar el grado del polinomio?

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

rng = np.random.default_rng(42)
x = rng.uniform(0, 10, 40).reshape(-1, 1)
y = 10 + 6 * x[:, 0] - 0.4 * x[:, 0]**2 + rng.normal(0, 3, 40)
X_train, X_test, y_train, y_test = train_test_split(x, y, test_size=0.3, random_state=42)

for grado in (1, 2, 5, 12):
    modelo = make_pipeline(
        PolynomialFeatures(grado, include_bias=False), StandardScaler(), LinearRegression()
    )
    # scikit-learn maximiza, por eso el error viene en negativo
    cv = -cross_val_score(modelo, X_train, y_train, cv=5, scoring="neg_mean_absolute_error").mean()
    modelo.fit(X_train, y_train)
    entreno = mean_absolute_error(y_train, modelo.predict(X_train))
    print(grado, round(entreno, 2), round(cv, 2))
```

| Grado | MAE entrenamiento | MAE validación cruzada | Diagnóstico |
|-------|------|------|-------------|
| 1 | 2,37 | 2,46 | Subajuste |
| **2** | 1,66 | **1,90** | Buen ajuste |
| 5 | 1,68 | 2,27 | Empieza a sobreajustar |
| 12 | 1,55 | 3,13 | Sobreajuste |

El grado 12 tiene el **mejor** entrenamiento y la **peor** validación. Si solo miraras el entrenamiento, elegirías
el peor modelo. Con el grado 2 ya elegido, recién ahí se usa la prueba: da un MAE de 1,94, muy cerca de lo estimado.

## Cuándo falla

- **Mirar la prueba muchas veces:** terminas sobreajustando a ella sin darte cuenta.
- **Mezclar al azar datos temporales:** los resultados salen mejores de lo que serán.
- **Preparar los datos fuera de la validación:** hay fuga en cada corte. Usa un pipeline.
- **Ignorar la variación:** un MAE de 5 ± 0,2 y uno de 4,9 ± 2 no son "mejor el segundo".
- **Pocos datos:** las estimaciones bailan mucho. Desconfía de diferencias pequeñas.

## Resumen

1. El error de entrenamiento no dice nada sobre el futuro; el de validación, sí.
2. Elige con validación cruzada y usa la prueba una sola vez.
3. Si hay tiempo de por medio, entrena con el pasado y valida con el futuro.

## Practica

- MAE de 3 en entrenamiento y 11 en validación: ¿qué pasa y qué probarías? ¿Y si fueran 10 y 11?
- ¿Qué validador usarías para ventas diarias? ¿Y para varias consultas de los mismos pacientes?

Ejercicio guiado: [4. Medir y validar](../../ejercicios/04-medir-y-validar.ipynb).
