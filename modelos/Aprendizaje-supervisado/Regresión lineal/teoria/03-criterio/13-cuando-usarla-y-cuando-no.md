# Cuándo usarla y cuándo no

## En palabras simples

La regresión lineal es como un destornillador: simple, confiable y lo primero que pruebas. No sirve para todo, pero
antes de sacar herramientas más grandes conviene saber si con esta basta.

## Para qué sirve

Para elegir con criterio. Aunque no termine siendo el modelo final, sirve como **referencia**: si uno complejo la
supera por muy poco, quizá no valga su costo.

## Cómo funciona

**Úsala cuando:**

- El objetivo es una cantidad continua.
- La relación es aproximadamente recta, o puedes volverla recta con variables nuevas.
- Necesitas **explicar** el resultado.
- Hay pocos datos: los modelos complejos se sobreajustan antes.
- Importan la velocidad, la sencillez y el bajo costo.

**Busca otra cosa cuando:**

| Situación | Alternativa |
|-----------|-------------|
| El objetivo es una categoría (sí / no) | Regresión logística |
| Conteos pequeños con muchos ceros | Regresión de Poisson |
| Muchas interacciones y cortes bruscos desconocidos | Random forest, gradient boosting |
| Muchos extremos reales que no puedes quitar | Regresión robusta (`HuberRegressor`) o cuantílica |
| Muchísimas variables | Ridge, Lasso |
| Serie temporal con estacionalidad compleja | Modelos de series de tiempo |
| Imágenes, audio, texto | Redes neuronales |
| Una regla simple ya funciona | La regla |

**Frente a los árboles de decisión** y sus variantes:

| | Regresión lineal | Árboles (boosting) |
|---|---|---|
| Curvas e interacciones | Las creas tú | Las encuentra solo |
| Explicación | Directa | Requiere herramientas extra |
| Pocos datos | Bien | Riesgo de sobreajuste |
| Fuera del rango visto | Extiende la recta (puede ser absurdo) | Se queda en el último valor conocido |
| Escalado | A veces | No |

**Orden sensato:** línea base → regresión lineal → lineal con buenas variables → Ridge / Lasso → modelo complejo. Pasa
al siguiente solo si la mejora justifica el costo.

## Ejemplo

La extrapolación, en un caso donde la realidad tiene techo (porcentaje de clientes que adoptan un producto):

```python
import numpy as np
from sklearn.linear_model import LinearRegression

mes = np.linspace(0, 10, 50)
adopcion = 100 / (1 + np.exp(-(mes - 5)))        # curva en S: de 0 % a 100 %

modelo = LinearRegression().fit(mes.reshape(-1, 1), adopcion)
modelo.predict([[5], [20], [-5]])                # [50., 243.9, -79.3]
```

Dentro del rango da un valor razonable. En el mes 20 predice 244 % de adopción, y antes del inicio, −79 %. El modelo no
sabe que esos valores son imposibles.

## Cuándo falla

Errores de **criterio**, no de cálculo:

- Saltar a un modelo complejo sin tener una referencia simple.
- Descartarla por "básica" sin haber trabajado las variables.
- Usarla para decir qué **causa** algo cuando solo muestra asociación.
- Forzarla cuando los residuos gritan que la relación no es recta.
- Ignorar que puede predecir valores imposibles (negativos, más del 100 %).

## Resumen

1. Es el primer modelo que se prueba y la vara con la que se miden los demás.
2. Brilla cuando hay que explicar o hay pocos datos.
3. No descubre curvas sola y extrapola sin límites.

## Practica

¿Regresión lineal, otra cosa o ningún modelo?

- Predecir si un correo es spam.
- Estimar el consumo eléctrico de una casa según área y temperatura.
- Calcular el IVA de una factura.
- Estimar el precio de un auto con 60 datos, y hay que justificarlo ante el cliente.

Ejercicio guiado: [1. Plantear el problema](../../ejercicios/01-plantear-el-problema.ipynb).
