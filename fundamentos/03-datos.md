# Datos

[← Índice](README.md)

## Análisis exploratorio

Conocer los datos **antes** de modelar. Preguntas a responder:

1. ¿Cuántas filas y columnas hay? ¿Qué representa una fila?
2. ¿Qué significa cada columna, en qué unidades está y de qué tipo es?
3. ¿Hay faltantes, duplicados o valores imposibles?
4. ¿Cómo se distribuye cada variable?
5. ¿Qué variables se relacionan entre sí (y con el objetivo, si lo hay)?

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "ciudad": ["Cali", "Bogotá", "Cali", "Cali", None],
    "talla": ["pequeña", "mediana", "grande", "grande", "mediana"],
    "area": [60, 80, 120, 120, np.nan],
    "precio": [200, 350, 380, 380, 2000],
})

df.shape
df.dtypes
df.describe(include="all")
df.isna().mean().sort_values(ascending=False)   # proporción de faltantes
df.duplicated().sum()
df["ciudad"].value_counts(dropna=False)
df.corr(numeric_only=True)
```

## Tipos de variables

| Tipo | Qué es | Ejemplo |
|------|--------|---------|
| Numérica continua | Cualquier valor en un rango | Área, temperatura |
| Numérica discreta | Conteos | Número de habitaciones |
| Categórica nominal | Categorías sin orden | Ciudad, color |
| Categórica ordinal | Categorías con orden | Bajo < medio < alto |
| Binaria | Dos valores | ¿Tiene garaje? |
| Fecha / hora | Momento en el tiempo | Fecha de venta |
| Texto, imagen, audio | No estructurados | Reseña, foto |

> Un número no siempre es una cantidad: un código postal o un ID son categorías.

## Valores faltantes

Primero pregunta **por qué** faltan:

| Caso | Significado | Ejemplo |
|------|-------------|---------|
| Al azar total (MCAR) | La ausencia no depende de nada | Se perdió un registro por un fallo |
| Al azar condicionado (MAR) | Depende de otra variable que sí tienes | Los jóvenes responden menos el ingreso |
| No al azar (MNAR) | Depende del propio valor que falta | Quien gana mucho oculta su ingreso |
| No aplica | No es un faltante | "Calidad de piscina" en una casa sin piscina |

| Estrategia | Cuándo |
|------------|--------|
| Eliminar filas | Son muy pocas y faltan al azar |
| Eliminar la columna | Falta casi todo y no aporta |
| Rellenar con mediana / media | Numéricas (mediana si hay extremos) |
| Rellenar con moda o "Desconocido" | Categóricas |
| Agregar columna `falta_x` | Que falte es información en sí misma |

```python
df["falta_area"] = df["area"].isna()
df["ciudad"] = df["ciudad"].fillna("Desconocido")
# La mediana se calcula con entrenamiento: en la práctica, usa SimpleImputer en un pipeline.
```

## Duplicados

```python
df.duplicated().sum()
df = df.drop_duplicates()
```

Antes de borrar, confirma que sean errores: dos ventas idénticas pueden ser reales. Si hay un identificador,
revisa también con `df.duplicated(subset=["id"])`.

## Valores extremos

Valores muy alejados del resto. Pueden ser un **error** (edad 500) o un caso **real** (una mansión).

| Método | Regla | Nota |
|--------|-------|------|
| IQR | Fuera de [Q1 − 1,5·IQR, Q3 + 1,5·IQR] | Funciona bien con datos sesgados |
| Z-score | $\lvert z \rvert > 3$, con $z = (x - \mu)/\sigma$ | Supone forma de campana; falla con pocos datos |

```python
q1, q3 = df["precio"].quantile([0.25, 0.75])
iqr = q3 - q1
extremos = df[(df["precio"] < q1 - 1.5 * iqr) | (df["precio"] > q3 + 1.5 * iqr)]
```

**Qué hacer:** corregir o eliminar si es un error; si es real, conservarlo, transformarlo (logaritmo), recortarlo
a un límite o usar métodos que resistan extremos. No borres solo porque "estorba".

## Codificación de categorías

Los modelos trabajan con números.

| Método | Cómo | Cuándo |
|--------|------|--------|
| One-hot | Una columna 0/1 por categoría | Nominales con pocas categorías |
| Ordinal | Un número según el orden | Ordinales |
| Frecuencia | Cuántas veces aparece la categoría | Muchas categorías |
| Target encoding | Promedio del objetivo por categoría | Muchas categorías; solo supervisado y con riesgo de fuga |

```python
pd.get_dummies(df, columns=["ciudad"])                               # one-hot
df["talla_num"] = df["talla"].map({"pequeña": 1, "mediana": 2, "grande": 3})   # ordinal
```

- No numeres categorías nominales (Cali = 1, Bogotá = 2): inventas un orden que no existe.
- En modelos lineales puede convenir quitar una columna one-hot (`drop_first=True`).
- En un pipeline, `OneHotEncoder(handle_unknown="ignore")` soporta categorías que no vio al entrenar.

## Escalado

Pone las variables en escalas comparables.

| Escalador | Fórmula | Resultado | Cuándo |
|-----------|---------|-----------|--------|
| `StandardScaler` | $(x - \mu)/\sigma$ | Media 0, desviación 1 | Opción por defecto |
| `MinMaxScaler` | $(x - min)/(max - min)$ | Entre 0 y 1 | Se necesita un rango fijo; sensible a extremos |
| `RobustScaler` | $(x - mediana)/IQR$ | Centrado en la mediana | Hay muchos extremos |

| ¿Necesita escalado? | Métodos |
|---------------------|---------|
| **Sí** | k-means, k-NN, SVM, PCA, redes neuronales, descenso del gradiente, modelos con regularización |
| **No** | Árboles de decisión, random forest, gradient boosting |

```python
from sklearn.preprocessing import StandardScaler

train = np.array([[60.0], [80.0], [120.0]])
test = np.array([[100.0]])

escalador = StandardScaler()
train_esc = escalador.fit_transform(train)   # aprende media y desviación
test_esc = escalador.transform(test)         # usa las mismas, sin recalcular
```

> Escalar cambia el rango, **no** la forma de la distribución.

## Crear y seleccionar variables

**Crear** (suele mejorar más que cambiar de modelo):

- Proporciones: `precio_m2`, `deuda / ingreso`.
- Diferencias: `antigüedad = año_venta − año_construcción`.
- De fechas: mes, día de la semana, es fin de semana.
- Agrupaciones: compras por cliente en los últimos 30 días.
- Transformaciones: logaritmo para colas largas.

**Seleccionar** (criterios que no dependen del modelo). Quita las columnas que:

- Tienen un solo valor o casi siempre el mismo.
- Son identificadores.
- Repiten la información de otra (correlación muy alta).
- Casi no tienen datos.
- No estarán disponibles en el momento de predecir.
- No deberían usarse por razones éticas o legales.

## Separación y fuga de datos

Se reserva una parte de los datos para medir cómo funciona con casos **no vistos**.

| Conjunto | Para qué | Proporción típica |
|----------|----------|-------------------|
| Entrenamiento | Aprender | 60–80 % |
| Validación | Elegir modelo e hiperparámetros | 10–20 % |
| Prueba | Evaluación final, una sola vez | 10–20 % |

- Con datos en el tiempo, entrena con el pasado y prueba con el futuro (no mezcles al azar).
- Con clases desbalanceadas, usa `stratify=y`.
- Si hay varias filas por persona, que no queden repartidas entre entrenamiento y prueba.

**Fuga de datos:** el modelo ve información que no tendrá en la vida real. Los resultados salen excelentes en
las pruebas y malos al usarlo.

**Regla:** primero separa, después haz `fit` (imputar, escalar, codificar, seleccionar) solo con entrenamiento.

> En no supervisado no siempre se separa, pero las demás reglas de este archivo aplican igual.
