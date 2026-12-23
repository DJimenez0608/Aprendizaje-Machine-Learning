# Matemáticas

[← Índice](README.md)

> Es material de consulta, no un requisito. Ven cuando te encuentres un término que no recuerdes.

## Vectores y matrices

| Objeto  | Qué es                | Ejemplo en ML                  | `shape`  |
|---------|-----------------------|--------------------------------|----------|
| Escalar | Un número             | El precio de una casa          | `()`     |
| Vector  | Lista de números      | Las `n` variables de una casa  | `(n,)`   |
| Matriz  | Tabla de números      | `m` casas con `n` variables    | `(m, n)` |
| Tensor  | Generalización a N ejes | Un lote de imágenes a color  | `(m, alto, ancho, 3)` |

Convención habitual: en `X`, **filas = ejemplos** y **columnas = variables**.

**Producto punto:** multiplica elemento a elemento y suma. Da un solo número.

$$\vec{w} \cdot \vec{x} = w_1x_1 + w_2x_2 + \dots + w_nx_n$$

**Multiplicación de matrices:** muchos productos punto a la vez. Las dimensiones internas deben coincidir:
`(m, n) @ (n, k) → (m, k)`.

```python
import numpy as np

X = np.array([[120, 3], [80, 2]])   # 2 casas, 2 variables
w = np.array([2, 10])

X @ w        # producto matricial -> array([270, 180])
X * w        # NO es lo mismo: multiplica elemento a elemento
X.T          # transpuesta: filas <-> columnas
```

## Distancias

Miden qué tan parecidos son dos ejemplos: a menor distancia, más parecidos.

| Distancia | Fórmula | Idea |
|-----------|---------|------|
| Euclidiana (L2) | $\sqrt{\sum (a_i - b_i)^2}$ | Línea recta. La más común. |
| Manhattan (L1) | $\sum \lvert a_i - b_i \rvert$ | Caminando por cuadras. Castiga menos las diferencias grandes. |
| Coseno | $1 - \dfrac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}$ | Compara la dirección, no el tamaño. Muy usada en texto. |

```python
a = np.array([1, 2])
b = np.array([4, 6])

np.linalg.norm(a - b)     # euclidiana -> 5.0
np.abs(a - b).sum()       # Manhattan  -> 7
1 - a @ b / (np.linalg.norm(a) * np.linalg.norm(b))   # coseno
```

> **Cuidado:** si una variable va de 0 a 1.000.000 y otra de 0 a 5, la primera domina la distancia.
> Solución: [escalar](03-datos.md#escalado).

## Media, mediana, varianza y desviación

| Medida | Qué dice | Nota |
|--------|----------|------|
| Media $\mu = \frac{1}{m}\sum x_i$ | El promedio | Sensible a valores extremos. |
| Mediana | El valor del centro al ordenar | Resiste los extremos. |
| Moda | El valor más frecuente | Sirve para categorías. |
| Varianza $\sigma^2 = \frac{1}{m}\sum (x_i - \mu)^2$ | Cuánto se dispersan los datos | Queda en unidades al cuadrado. |
| Desviación estándar $\sigma$ | Raíz de la varianza | En las mismas unidades que los datos. |
| Cuartiles e IQR | Q1 = 25 %, Q3 = 75 %, IQR = Q3 − Q1 | El ancho del 50 % central. |

```python
x = np.array([2, 3, 3, 4, 100])
np.mean(x)      # 22.4  (arrastrada por el 100)
np.median(x)    # 3.0
np.std(x)       # desviación estándar
```

> **Detalle:** NumPy divide por `m` (población) y pandas por `m − 1` (muestra). Por eso `np.std` y
> `Series.std` dan resultados distintos. Se controla con el parámetro `ddof`.

## Correlación

Mide si dos variables se mueven juntas. Va de **−1** a **1**.

- Cerca de **1**: cuando una sube, la otra sube.
- Cerca de **−1**: cuando una sube, la otra baja.
- Cerca de **0**: no hay relación **lineal** (puede haber otra, por ejemplo en forma de U).

**Pearson** mide relación lineal. **Spearman** mide si una crece cuando la otra crece (aunque no sea en línea
recta) y resiste mejor los extremos.

```python
import pandas as pd

df = pd.DataFrame({"area": [50, 80, 120, 200], "precio": [100, 170, 230, 420]})
df.corr()                     # Pearson
df.corr(method="spearman")
```

> **Correlación no implica causalidad.** Las ventas de helado y los ahogamientos suben juntos porque ambos
> dependen del calor.

## Distribuciones

Describen qué valores toma una variable y con qué frecuencia. Se ven con un histograma.

| Distribución | Forma / uso | Ejemplo |
|--------------|-------------|---------|
| Normal | Campana simétrica | Estaturas, errores de medición |
| Uniforme | Todos los valores igual de probables | Un dado |
| Bernoulli | Dos resultados (0 / 1) | ¿Compró o no? |
| Binomial | Número de éxitos en `n` intentos | Caras en 10 lanzamientos |
| Sesgada (cola larga) | Muchos valores pequeños y pocos enormes | Ingresos, precios de vivienda |

- **Regla de la normal:** cerca del 68 % de los datos está a ±1σ, el 95 % a ±2σ y el 99,7 % a ±3σ.
- Si una variable tiene cola larga a la derecha, `np.log1p(x)` suele acercarla a una forma simétrica.

## Probabilidad básica

Un número entre 0 (imposible) y 1 (seguro).

| Regla | Fórmula |
|-------|---------|
| Complemento | $P(\text{no } A) = 1 - P(A)$ |
| Unión (A o B) | $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ |
| Condicional (A sabiendo B) | $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$ |
| Independencia | $P(A \cap B) = P(A)\,P(B)$ |
| Bayes | $P(A \mid B) = \dfrac{P(B \mid A)\,P(A)}{P(B)}$ |

**Por qué importa Bayes:** una enfermedad afecta al 1 % de la gente. Una prueba detecta el 99 % de los enfermos y
da falso positivo en el 5 % de los sanos. Si sale positiva, la probabilidad de estar enfermo es:

$$\frac{0{,}99 \times 0{,}01}{0{,}99 \times 0{,}01 + 0{,}05 \times 0{,}99} \approx 17\,\%$$

Cuando algo es raro, hasta una buena prueba produce muchas falsas alarmas.

## Optimización

**Idea central de gran parte del ML:** definir un número que mida qué tan mal lo hace el modelo
(**función de costo**) y buscar los parámetros que lo hagan lo más pequeño posible.

- **Parámetros:** lo que el modelo aprende (por ejemplo, `w` y `b`).
- **Hiperparámetros:** lo que eliges tú antes de entrenar (por ejemplo, la tasa de aprendizaje).
- **Derivada:** cuánto cambia el resultado si muevo un poco una entrada.
- **Gradiente:** las derivadas respecto a todos los parámetros. Apunta hacia donde el costo **sube** más rápido.
- **Descenso del gradiente:** dar pasos en sentido contrario al gradiente.

$$w := w - \alpha \frac{\partial J}{\partial w}$$

$J$ es el costo y $\alpha$ la tasa de aprendizaje. Si $\alpha$ es muy pequeña, avanza lento; si es muy grande,
se pasa del mínimo y puede divergir.

```python
# Minimizar J(w) = (w - 3)^2. La derivada es 2(w - 3).
w = 0.0
for _ in range(100):
    w -= 0.1 * 2 * (w - 3)
print(w)    # ≈ 3.0
```

> No todos los modelos se entrenan con gradiente: los árboles de decisión, por ejemplo, usan otra estrategia.
