# Preparación de datos

## En palabras simples

La regresión lineal solo sabe multiplicar números y sumarlos. Antes de entrenar hay que convertir los datos reales
(con huecos, texto y errores) en una tabla de números que tenga sentido.

Las técnicas generales están en [Fundamentos: Datos](../../../../../fundamentos/03-datos.md). Aquí va lo que le
importa **a este modelo**.

## Para qué sirve

- Que el modelo pueda entrenarse: scikit-learn no acepta faltantes ni texto en `LinearRegression`.
- Que los pesos signifiquen algo.
- Que un dato malo no incline toda la recta.

## Cómo funciona

**Orden recomendado:**

1. Corregir errores evidentes (valores imposibles, unidades mezcladas, duplicados).
2. **Separar entrenamiento y prueba.**
3. Aprender las transformaciones (mediana, escala, categorías) **solo con entrenamiento**.
4. Aplicarlas a ambos conjuntos.

**Qué le afecta a la regresión lineal:**

| Situación | Efecto | Qué hacer |
|-----------|--------|-----------|
| Faltantes | Error al entrenar | Imputar y, si informa, agregar `falta_x` |
| Categorías nominales | No se pueden multiplicar | One-hot |
| Códigos numéricos (mes, zona) | Se leen como cantidades | Tratarlos como categorías |
| Extremos | Inclinan la recta | Revisar: corregir, transformar o conservar |
| Columnas repetidas | Pesos inestables | Quitar una |
| Escalas muy distintas | No cambia las predicciones de `LinearRegression` | Escalar si hay gradiente o regularización |

**La trampa de las variables ficticias.** Con one-hot de 3 zonas, las tres columnas siempre suman 1, igual que la
columna del intercepto. Esa redundancia exacta hace que los pesos no sean únicos. Se arregla quitando una
categoría (`drop="first"`), que pasa a ser la **referencia**: los demás pesos se leen como la diferencia contra ella.

| Objetivo | ¿Quitar una categoría? |
|----------|------------------------|
| Interpretar pesos o hacer inferencia | Sí |
| Solo predecir, con regularización | No es necesario |

## Ejemplo

```python
import numpy as np
import pandas as pd
from sklearn.preprocessing import OneHotEncoder

df = pd.DataFrame({
    "km": [2.0, 5.0, np.nan, 8.0, 3.0, 4000.0],       # 4000: alguien anotó metros
    "zona": ["norte", "sur", "centro", "sur", "norte", "centro"],
    "minutos": [16, 28, 20, 41, 19, 24],
})

# 1. Error evidente: ningún pedido urbano recorre 4000 km. Son metros.
df["km"] = df["km"].where(df["km"] < 100, df["km"] / 1000)      # 4000 -> 4.0

# 2. Separar (aquí a mano, para verlo claro)
train, test = df.iloc[:4].copy(), df.iloc[4:].copy()

# 3. Aprender solo con entrenamiento
mediana = train["km"].median()                                  # 5.0
train["km"] = train["km"].fillna(mediana)
test["km"] = test["km"].fillna(mediana)                         # la misma mediana

# 4. One-hot dejando "centro" como referencia
codificador = OneHotEncoder(drop="first", sparse_output=False).fit(train[["zona"]])
codificador.get_feature_names_out()       # ['zona_norte', 'zona_sur']
codificador.transform(test[["zona"]])     # norte -> [1, 0]; centro -> [0, 0]
```

Si el peso de `zona_sur` fuera 6, se leería: "en el sur se tarda 6 minutos más que en el **centro**, con los mismos km".

En un proyecto real esto se hace dentro de un [pipeline](../04-produccion/14-pipelines.md).

## Cuándo falla

- **Imputar o escalar antes de separar:** el modelo recibe información de la prueba (ver
  [Fuga de datos](../02-evaluacion/07-fuga-de-datos.md)).
- **Tratar códigos como cantidades:** con `mes` como número, el modelo asume que diciembre "vale" 12 veces enero.
- **Borrar extremos porque molestan:** si son reales, el modelo fallará justo cuando vuelvan a ocurrir.
- **Rellenar sin preguntar por qué falta:** un 0 puede ser "no hay", "no se midió" o un sensor dañado.
- **Categorías nuevas:** una zona que no estaba en entrenamiento causa error si no se usa `handle_unknown="ignore"`.

## Resumen

1. Corrige, separa, aprende con entrenamiento y aplica a todo, en ese orden.
2. Las categorías van en one-hot; quita una si vas a interpretar los pesos.
3. Un número no siempre es una cantidad, y un extremo no siempre es un error.

## Practica

- Una columna `dia_semana` va de 0 a 6. ¿Qué asume el modelo si la dejas así? ¿Cómo la codificarías?
- ¿Por qué `test` se rellena con la mediana de `train` y no con la suya?

Ejercicio guiado: [4. Limpiar sin hacer trampa](../../ejercicios/04-limpiar-sin-hacer-trampa.ipynb).
