# Interpretación de coeficientes

## En palabras simples

Cada peso responde: "si esta variable sube 1 unidad **y todo lo demás se queda igual**, ¿cuánto cambia la
predicción?". La parte en negrita es la que casi siempre se olvida.

## Para qué sirve

Es la gran ventaja de la regresión lineal: además de predecir, explica. Permite decir "cada paquete adicional se
asocia con 2 minutos más" y discutirlo con alguien que no sabe de ML.

## Cómo funciona

**Según el tipo de variable:**

| Variable | Cómo se lee el peso |
|----------|---------------------|
| Numérica | Cambio en $\hat{y}$ por cada unidad más |
| Binaria (0/1) | Diferencia entre tenerlo y no tenerlo |
| One-hot | Diferencia contra la categoría de referencia |
| Intercepto | Predicción cuando todo vale 0 (a veces no tiene sentido real) |

**Si hay transformaciones, cambia la lectura:**

| Modelo | Lectura de $w$ |
|--------|----------------|
| $y$ con $x$ | +1 en $x$ → $+w$ en $y$ |
| $\log(y)$ con $x$ | +1 en $x$ → $y$ se multiplica por $e^w$ (si $w$ es pequeño, ≈ $100w$ %) |
| $y$ con $\log(x)$ | +1 % en $x$ → ≈ $w/100$ en $y$ |
| $\log(y)$ con $\log(x)$ | +1 % en $x$ → ≈ $w$ % en $y$ |
| $x$ escalada | +1 **desviación estándar** en $x$ → $+w$ en $y$ |
| Con $x^2$ o interacción | El efecto depende del valor: no se lee cada peso por separado |

**Un peso grande no significa variable importante.** Depende de las unidades: el peso por kilómetro es 1.000 veces el
peso por metro, y el modelo es el mismo. Para comparar importancia, escala las variables antes.

**Asociación no es causa.** El peso describe cómo se mueven juntas las cosas en **estos** datos. Si los pedidos con
moto nueva llegan antes, puede ser porque las motos nuevas se asignan a zonas con menos tráfico. Para hablar de
causas hace falta un experimento o un análisis causal.

## Ejemplo

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(42)
n = 300
X = pd.DataFrame({
    "km": rng.uniform(1, 15, n),
    "paquetes": rng.integers(1, 8, n),
    "lluvia": rng.integers(0, 2, n),
})
y = 8 + 3 * X["km"] + 2 * X["paquetes"] + 6 * X["lluvia"] + rng.normal(0, 4, n)

modelo = LinearRegression().fit(X, y)
modelo.intercept_                 # 7.7
modelo.coef_                      # [2.99, 1.99, 6.22]

X_esc = StandardScaler().fit_transform(X)
LinearRegression().fit(X_esc, y).coef_      # [12.15, 4.09, 3.11]
```

| Variable | Peso original | Lectura | Peso escalado |
|----------|------|---------|------|
| `km` | 2,99 | Cada km suma unos 3 min, con iguales paquetes y clima | **12,15** |
| `paquetes` | 1,99 | Cada paquete suma unos 2 min | 4,09 |
| `lluvia` | 6,22 | Con lluvia se tarda unos 6 min más | 3,11 |

En la columna original, `lluvia` parece lo más importante. Al escalar se ve que lo que más mueve los tiempos es la
**distancia**, porque varía mucho más.

**Multicolinealidad.** Se agregan `millas` junto a `km` (la misma información) y se repite con tres muestras distintas.
El efecto real es 3 por km:

| Muestra | Peso `km` | Peso `millas` | Predicción a 10 km |
|---------|------|------|------|
| 1 | 1,9 | 1,7 | 37,9 |
| 2 | 2,7 | 0,4 | 38,5 |
| 3 | 2,2 | 1,4 | 38,3 |

La predicción casi no cambia, pero los pesos sí: el modelo no sabe cómo repartir el efecto entre dos columnas que
dicen lo mismo. **Se puede predecir, pero no interpretar.**

## Cuándo falla

- **Variables muy correlacionadas:** pesos inestables o con el signo contrario al esperado.
- **Falta una variable importante:** su efecto se le carga a otra que se le parece. Al agregarla, los pesos cambian.
- **"Todo lo demás igual" es imposible:** no se puede subir la temperatura dejando fija la sensación térmica.
- **Extrapolar la lectura:** "cada km suma 3 minutos" vale en el rango observado, no a 200 km.
- **Interpretar un modelo que predice mal:** si no describe los datos, sus pesos tampoco.

## Resumen

1. Un peso es el cambio por unidad **con lo demás constante**.
2. Para comparar importancia, escala primero.
3. Es asociación, no causa, y con variables repetidas no es confiable.

## Practica

- El peso de `zona_sur` es −4 y la referencia es `centro`. Escríbelo en una frase para un cliente.
- Un modelo dice que más bomberos se asocian con más daños en un incendio. ¿Qué variable falta?

Ejercicio guiado: [8. Explicar el modelo](../../ejercicios/08-explicar-el-modelo.ipynb).
