# Monitoreo

## En palabras simples

El modelo aprendió cómo era el mundo en una fecha. El mundo cambia y el modelo no se entera. Monitorear es revisar con
regularidad si sigue acertando, antes de que lo descubra un cliente.

## Para qué sirve

- Detectar a tiempo que el modelo se degradó.
- Saber **por qué**: no se arregla igual un sensor dañado que un cambio de hábitos.
- Decidir cuándo reentrenar con datos y no por intuición.

## Cómo funciona

**Qué puede cambiar:**

| Cambio | Qué pasa | Ejemplo |
|--------|----------|---------|
| **En los datos** (*data drift*) | Las $x$ son distintas, la relación es la misma | Se abre una zona más lejana |
| **En la relación** (*concept drift*) | Las mismas $x$ ahora dan otra $y$ | Obras: los mismos km tardan más |
| **En la calidad** | Algo se rompió | Una columna llega en metros o vacía |

**Qué vigilar, de más rápido a más lento:**

| Nivel | Qué | ¿Necesita el valor real? |
|-------|-----|--------------------------|
| Servicio | ¿Corre? ¿Cuánto tarda? ¿Hay errores? | No |
| Datos | Faltantes, rangos, categorías nuevas, promedios | No |
| Predicciones | ¿Su promedio o su dispersión cambiaron? | No |
| Desempeño | MAE y **sesgo** por semana | Sí |
| Negocio | ¿La decisión mejoró? | Sí |

El valor real a veces tarda en llegar (un pedido, una hora; un crédito, años). Mientras tanto, los datos y las
predicciones son la única alerta temprana.

**El sesgo es la mejor alarma para regresión.** Si los errores promedian cerca de 0, hay ruido. Si de pronto casi todos
son positivos, la realidad se movió.

**Alertas:** compara siempre contra la **línea base** y contra el error que tenías en la prueba. Por ejemplo: avisar si
el MAE de la semana supera 1,5 veces el de la prueba, dos semanas seguidas.

**Reentrenar:**

| Estrategia | Ventaja | Riesgo |
|------------|---------|--------|
| Cada cierto tiempo | Simple y predecible | Puede ser tarde, o innecesario |
| Cuando hay alerta | Responde a un motivo | Requiere buen monitoreo |

El modelo nuevo debe **ganarle al actual** en datos recientes antes de reemplazarlo. Guarda la versión anterior para
poder volver atrás.

## Ejemplo

El modelo se entrenó con rutas de 1 a 10 km. Después ocurren dos cambios distintos:

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(42)

def pedidos(n, km_max, minutos_extra):
    km = rng.uniform(1, km_max, n)
    return pd.DataFrame({"km": km, "minutos": 8 + 3 * km + minutos_extra + rng.normal(0, 4, n)})

train = pedidos(500, 10, 0)
modelo = LinearRegression().fit(train[["km"]], train["minutos"])

semanas = {
    "normal": pedidos(200, 10, 0),
    "zona nueva": pedidos(200, 20, 0),       # cambian los datos
    "obras": pedidos(200, 10, 12),           # cambia la relación
}
for nombre, s in semanas.items():
    error = s["minutos"] - modelo.predict(s[["km"]])
    fuera = (s["km"] > train["km"].max()).mean()
    print(nombre, round(s["km"].mean(), 1), round(fuera, 2), round(error.abs().mean(), 1), round(error.mean(), 1))
```

| Semana | km promedio | Fuera de rango | MAE | Sesgo | Diagnóstico |
|--------|------|------|------|------|-------------|
| Normal | 5,6 | 0 % | 3,4 | 0,2 | Todo en orden |
| Zona nueva | 10,6 | 51 % | 3,2 | 0,0 | Los datos cambiaron, el modelo **aguanta** |
| Obras | 5,4 | 0 % | 12,4 | 12,4 | La relación cambió: hay que actuar |

Dos lecciones:

- **Zona nueva:** un cambio en los datos es un aviso, no una falla. Aquí aguantó porque la relación seguía siendo recta;
  si fuera curva, habría fallado.
- **Obras:** las $x$ se ven perfectas. Sin medir el error, nadie lo notaría.

## Cuándo falla

- **Vigilar solo el servicio:** responde rápido y sin errores... con predicciones malas.
- **No guardar las predicciones:** sin entrada, predicción, fecha y versión, no hay con qué comparar después.
- **Demasiadas alertas:** si suenan a diario, se ignoran.
- **Reentrenar con datos dañados:** el modelo aprende el error. Primero el diagnóstico.
- **Olvidar la estacionalidad:** diciembre siempre es distinto; compáralo con el diciembre anterior.

## Resumen

1. Los modelos se degradan aunque nadie los toque.
2. Vigila datos, predicciones y error; el sesgo delata los cambios de relación.
3. Diagnostica antes de reentrenar, y reemplaza solo si el nuevo gana.

## Practica

- El MAE pasó de 4 a 9 y el sesgo sigue en 0. ¿Qué pudo haber pasado? ¿Y si el sesgo fuera +8?
- Escribe dos alertas para el modelo de entregas, con su umbral y la acción que dispara cada una.

Ejercicio guiado: [9. Del notebook al mundo real](../../ejercicios/09-del-notebook-al-mundo-real.ipynb).
