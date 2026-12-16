# Herramientas

[← Índice](README.md)

| Herramienta | Para qué |
|-------------|----------|
| NumPy | Cálculo con vectores y matrices |
| pandas | Tablas de datos |
| Matplotlib / Seaborn | Gráficas |
| scikit-learn | Preparar datos y entrenar modelos |
| SQL | Sacar datos de una base de datos |
| Git | Historial de versiones |

**Entorno aislado por proyecto:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas matplotlib seaborn scikit-learn jupyter
pip freeze > requirements.txt
```

## NumPy

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5, 6])

M = a.reshape(2, 3)          # 2 filas, 3 columnas
M.shape                      # (2, 3)
M[0]                         # primera fila
M[:, 1]                      # segunda columna
a[a > 3]                     # filtrar -> array([4, 5, 6])

M.sum(axis=0)                # suma por columna
M.sum(axis=1)                # suma por fila
M - M.mean(axis=0)           # broadcasting: resta la media de cada columna

np.zeros((2, 3))
np.arange(0, 10, 2)          # 0, 2, 4, 6, 8
rng = np.random.default_rng(42)
rng.normal(size=5)           # aleatorios reproducibles
```

- **Vectorizar:** operar sobre arrays completos en vez de usar ciclos `for`. Es más corto y mucho más rápido.
- **Broadcasting:** NumPy "estira" el array pequeño para que las formas coincidan. Se comparan de derecha a
  izquierda: cada dimensión debe ser igual o valer 1.

## pandas

`DataFrame` es una tabla y `Series` es una columna.

```python
import pandas as pd

df = pd.DataFrame({
    "ciudad": ["Cali", "Bogotá", "Cali", "Medellín"],
    "area": [60, 80, 120, 90],
    "precio": [200, 350, 380, 300],
})
# Desde archivo: df = pd.read_csv("datos.csv")

df.head()                                  # primeras filas
df.info()                                  # tipos y nulos
df.describe()                              # resumen numérico

df["area"]                                 # una columna
df[["area", "precio"]]                     # varias columnas
df.loc[df["area"] > 70, "precio"]          # filtrar filas y elegir columna
df.iloc[0:2]                               # por posición

df["precio_m2"] = df["precio"] / df["area"]
df.sort_values("precio", ascending=False)
df.groupby("ciudad")["precio"].mean()
df["ciudad"].value_counts()

barrios = pd.DataFrame({"ciudad": ["Cali", "Bogotá"], "region": ["Pacífico", "Andina"]})
df.merge(barrios, on="ciudad", how="left")     # unir tablas
```

## Gráficas

**Matplotlib** da control total. **Seaborn** hace gráficas estadísticas con menos código.

| Quiero ver... | Gráfica | Seaborn |
|---------------|---------|---------|
| Distribución de una variable | Histograma | `sns.histplot` |
| Extremos y cuartiles | Caja (boxplot) | `sns.boxplot` |
| Relación entre dos numéricas | Dispersión | `sns.scatterplot` |
| Cantidad por categoría | Barras | `sns.countplot` |
| Evolución en el tiempo | Líneas | `sns.lineplot` |
| Correlaciones | Mapa de calor | `sns.heatmap` |

```python
import matplotlib.pyplot as plt
import seaborn as sns

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
sns.histplot(data=df, x="precio", ax=ax[0])
sns.scatterplot(data=df, x="area", y="precio", ax=ax[1])
ax[0].set_title("Distribución del precio")
ax[1].set_title("Área vs. precio")
plt.tight_layout()
plt.show()

sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", vmin=-1, vmax=1)
plt.show()
```

## scikit-learn

Casi todo usa los mismos métodos:

| Método | Qué hace | Se usa en |
|--------|----------|-----------|
| `fit` | **Aprende** de los datos (una media, unos pesos...) | Solo entrenamiento |
| `transform` | **Aplica** lo aprendido para modificar los datos | Entrenamiento y prueba |
| `fit_transform` | Las dos cosas a la vez | Solo entrenamiento |
| `predict` | Produce predicciones | Datos nuevos |

- **Transformador:** tiene `fit` y `transform` (por ejemplo, un escalador).
- **Estimador / modelo:** tiene `fit` y, normalmente, `predict`.

**Pipeline:** encadena los pasos en un solo objeto. Evita olvidar pasos y evita la
[fuga de datos](03-datos.md#separación-y-fuga-de-datos).

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

X = df[["area", "ciudad"]]
y = df["precio"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

numericas = Pipeline([
    ("imputar", SimpleImputer(strategy="median")),
    ("escalar", StandardScaler()),
])
preparar = ColumnTransformer([
    ("num", numericas, ["area"]),
    ("cat", OneHotEncoder(handle_unknown="ignore"), ["ciudad"]),
])
modelo = Pipeline([("preparar", preparar), ("regresion", LinearRegression())])

modelo.fit(X_train, y_train)     # aprende solo con entrenamiento
modelo.predict(X_test)           # aplica los mismos pasos y predice
```

## SQL

```sql
SELECT ciudad,
       COUNT(*)      AS cantidad,
       AVG(precio)   AS precio_medio
FROM viviendas
WHERE area > 50              -- filtra filas
GROUP BY ciudad
HAVING COUNT(*) >= 10        -- filtra grupos
ORDER BY precio_medio DESC
LIMIT 5;

SELECT v.precio, c.region
FROM viviendas v
LEFT JOIN ciudades c ON c.ciudad = v.ciudad;
```

| JOIN | Conserva |
|------|----------|
| `INNER` | Solo las filas que coinciden en ambas tablas |
| `LEFT` | Todas las de la izquierda (con `NULL` donde no hay pareja) |
| `FULL` | Todas las de ambas |

Para detectar nulos se usa `IS NULL`, no `= NULL`.

## Git

```bash
git init                          # crear repositorio
git status                        # qué cambió
git diff                          # ver los cambios
git add archivo.py                # preparar
git commit -m "Agrega limpieza"   # guardar versión
git log --oneline                 # historial

git switch -c experimento         # crear rama y cambiar a ella
git switch main
git merge experimento

git push                          # subir al remoto
git pull                          # traer del remoto
```

**En proyectos de ML**, agrega a `.gitignore`:

```
.venv/
__pycache__/
.ipynb_checkpoints/
.env
datos/
```

No subas contraseñas ni datos sensibles. Los datos pesados tampoco: anota de dónde se descargan.
