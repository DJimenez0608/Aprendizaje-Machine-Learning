# Entrenar un modelo

## En palabras simples

Tienes ejemplos con respuesta (apartamentos con su precio) y quieres estimar la respuesta de casos nuevos. La regresión
lineal busca la recta que pasa más cerca de todos los puntos. De buscarla se encarga scikit-learn; tú decides qué datos
le das y si el resultado sirve.

## Para qué sirve

- **Predecir:** dar una distancia y obtener los minutos estimados.
- **Explicar:** decir cuántos minutos se asocian con cada kilómetro adicional.

## Cómo funciona

Casi todos los modelos de scikit-learn se usan igual:

| Paso | Código | Qué ocurre |
|------|--------|------------|
| Elegir | `modelo = LinearRegression()` | Se crea vacío, no sabe nada |
| Entrenar | `modelo.fit(X, y)` | Aprende de los ejemplos |
| Predecir | `modelo.predict(X_nuevo)` | Aplica lo aprendido |
| Medir | `mean_absolute_error(y_real, pred)` | Dice cuánto falla |

`X` es una **tabla** (filas = ejemplos, columnas = variables) y `y` es una sola columna con las respuestas.

**Qué aprende.** Un número por columna y uno fijo:

$$\text{predicción} = \text{peso}_1 \times x_1 + \text{peso}_2 \times x_2 + \dots + \text{intercepto}$$

- **Peso** (`coef_`): cuánto cambia la predicción cuando esa variable sube 1 unidad y las demás no cambian.
- **Intercepto** (`intercept_`): la parte fija. A veces no tiene sentido real: nadie arrienda un apartamento de 0 m².

**Qué significa "la mejor recta".** La que hace más pequeña la suma de los errores **al cuadrado**. Así los errores
positivos y negativos no se cancelan, y los grandes pesan mucho más. Por eso un solo dato extremo puede mover la recta.

## Ejemplo

```python
import pandas as pd
from sklearn.linear_model import LinearRegression

pedidos = pd.DataFrame({"km": [1, 2, 3, 4, 5], "minutos": [12, 15, 21, 24, 28]})

X = pedidos[["km"]]            # doble corchete: tabla
y = pedidos["minutos"]         # un corchete: columna

modelo = LinearRegression().fit(X, y)
modelo.coef_, modelo.intercept_                   # (array([4.1]), 7.7)
modelo.predict(pd.DataFrame({"km": [6]}))         # array([32.3])
```

**Lectura:** hay unos 7,7 minutos fijos y cada kilómetro suma 4,1.

Para usar más variables solo cambia la lista de columnas: `pedidos[["km", "paquetes"]]`. El resto queda igual.

## Cuándo falla

- **La relación no es recta:** `fit` siempre devuelve una recta, aunque no tenga sentido. Grafica primero.
- **Valores extremos:** un solo punto raro puede inclinarla entera.
- **Extrapolar:** con datos de 1 a 5 km, predecir 100 km es inventar.
- **Columnas repetidas:** predice bien, pero los pesos dejan de ser confiables (ver
  [Coeficientes](../03-criterio/09-interpretacion-de-coeficientes.md)).
- **`Expected 2D array`:** pasaste una columna donde iba una tabla. Usa doble corchete.

## Resumen

1. Elegir, `fit`, `predict` y medir: el mismo ciclo sirve para casi todos los modelos.
2. El modelo aprende un peso por variable y un intercepto.
3. Que `fit` no dé error no significa que el modelo sea bueno.

## Practica

- Con el modelo de arriba, ¿cuánto estima para 2,5 km? Calcúlalo con los pesos y compruébalo con `predict`.
- Cambia 28 por 60 y vuelve a entrenar. ¿Cuánto se movió el peso?

Ejercicio guiado: [2. Tu primer modelo](../../ejercicios/02-tu-primer-modelo.ipynb).

¿Quieres ver las cuentas? Están en [Mínimos cuadrados](../a-fondo/minimos-cuadrados.md) (opcional).
