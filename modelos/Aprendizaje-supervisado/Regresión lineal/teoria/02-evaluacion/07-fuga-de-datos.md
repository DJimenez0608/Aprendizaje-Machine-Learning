# Fuga de datos

## En palabras simples

Hay fuga cuando el modelo, al entrenar o al evaluarse, usa información que **no tendría** en el momento real de
predecir. Es como presentar un examen con las respuestas pegadas al final de la hoja: la nota es excelente, pero
no demuestra nada.

## Para qué sirve

Reconocerla evita el error más caro de ML: un modelo que se ve perfecto en las pruebas y fracasa al usarlo. No da
ningún mensaje de error; hay que buscarla a propósito.

## Cómo funciona

| Tipo | Qué pasa | Ejemplo en entregas |
|------|----------|---------------------|
| **Del objetivo** | Una variable contiene la respuesta o se calcula a partir de ella | `hora_entrega`, `velocidad_media` |
| **Temporal** | Se usa información del futuro | El promedio del mes completo para predecir el día 10 |
| **De preparación** | Se aprende de todos los datos antes de separar | Escalar o elegir variables con todo el conjunto |
| **Por grupos** | El mismo caso aparece en entrenamiento y prueba | Pedidos duplicados en ambos lados |

**La pregunta que las detecta casi todas.** Para cada columna:

> En el momento exacto de predecir, ¿ya conozco este valor?

**Casos que parecen inofensivos:**

- **Partes del objetivo:** si `total = a + b`, usar `a` y `b` no es predecir, es sumar.
- **Valores medidos frente a pronosticados:** el histórico guarda la lluvia que **cayó**, pero al predecir mañana
  solo tendrás un **pronóstico**. El error real será algo mayor que el medido.
- **Variables con retraso:** "ventas de ayer" es válida solo si ayer ya está registrado cuando predices.

**Señales de alarma:**

- Un R² sospechosamente alto (0,99 en un problema difícil).
- Una variable con un peso mucho más dominante de lo razonable.
- Resultados en uso real muy inferiores a los de prueba.

**Prevención:**

1. Escribe en qué momento se predice y revisa las columnas una por una.
2. Separa **antes** de calcular cualquier cosa que aprenda de los datos.
3. Mete todas las transformaciones en un [pipeline](../04-produccion/14-pipelines.md).
4. Con datos temporales, separa por fecha.

## Ejemplo

Datos de **puro ruido**: no hay nada que aprender. Aun así, elegir las variables antes de validar hace parecer que sí:

```python
import numpy as np
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(42)
X = rng.normal(size=(100, 2000))     # 2000 variables inventadas
y = rng.normal(size=100)             # un objetivo sin relación con ellas

# MAL: elige las 20 "mejores" mirando todos los datos y después valida
X_elegidas = SelectKBest(f_regression, k=20).fit_transform(X, y)
cross_val_score(LinearRegression(), X_elegidas, y, cv=5, scoring="r2").mean()    # 0.37

# BIEN: la selección ocurre dentro de cada corte
modelo = make_pipeline(SelectKBest(f_regression, k=20), LinearRegression())
cross_val_score(modelo, X, y, cv=5, scoring="r2").mean()                         # -0.49
```

El primer resultado dice "explico el 37 % de la variación" de algo que es azar. El segundo dice la verdad: peor que
predecir la media.

## Cuándo falla

El pipeline **no** lo resuelve todo. Protege de la fuga de preparación, pero no puede saber que:

- Una columna se llena después del evento.
- Las filas están ordenadas en el tiempo y las mezclaste.
- Un mismo cliente aparece en los dos conjuntos.

Eso solo se detecta entendiendo de dónde sale cada dato. Y no te vayas al otro extremo: una variable muy útil no es
fuga por ser útil, sino por **no estar disponible** al predecir.

## Resumen

1. Fuga = usar información que no existirá al predecir.
2. Pregunta columna por columna: "¿esto ya lo sé en ese momento?".
3. Si el resultado es demasiado bueno, investiga antes de celebrar.

## Practica

Quieres predecir **al inicio del mes** cuánto gastará un cliente. ¿Cuáles tienen fuga y por qué?

- Gasto del mes anterior.
- Número de compras de este mes.
- Promedio histórico del cliente calculado con todo el archivo.
- Ciudad del cliente.

Ejercicio guiado: [3. Limpiar sin hacer trampa](../../ejercicios/03-limpiar-sin-hacer-trampa.ipynb).
