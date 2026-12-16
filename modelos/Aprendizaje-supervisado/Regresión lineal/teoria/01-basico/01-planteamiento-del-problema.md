# Planteamiento del problema

## En palabras simples

Una vez teniendo claro que regresión lineal es lo que necesitamos para resolver el problema (predecir un número),
está el segundo nivel: plantear el problema. En regresión lineal tenemos que tener claro cuál es el número que
queremos estimar, con qué información, en qué momento y para qué decisión se usará este resultado.

## Para qué sirve

Convertir una necesidad vaga del negocio en una pregunta que podamos resolver con datos. Por ejemplo, el jefe nos
dice: "Queremos mejorar las entregas", pero eso no nos dice nada. Entonces entra la pregunta mejorada: "¿Cuánto
tiempo tardará este pedido si lo hacemos por el lado X o por el lado Y?".

## Cómo funciona

- **¿Qué decisión se va a tomar?** Si el modelo no va a cambiar ninguna acción, lo más probable es que no se
  necesite uno.
- **¿Cuál es la variable objetivo (Y)?** Se espera un resultado numérico y medible.
- **¿Qué representa cada fila de los datos?** Es un pedido, un cliente, un día, un empleado, un proyecto, un
  viaje, etc.
- **¿Cuáles son las variables predictoras (X)?** Son los datos medibles que ayudan a estimar o comparar Y.
- **¿En qué momento se predice?** Solo sirven las variables que ya se conocen en ese instante. Lo que se sabe
  después no se puede usar (ver [Fuga de datos](../02-evaluacion/07-fuga-de-datos.md)).
- **¿Contra qué se compara?** Define una **línea base**: lo que harías sin modelo, por ejemplo predecir siempre
  el promedio. Si el modelo no la supera, no aporta.
- **¿Qué error es aceptable?** Decídelo **antes** de ver resultados y en unidades reales ("fallar por menos de 5
  minutos en promedio").

## Ejemplo

Necesidad: "Queremos mejorar las entregas".

| Pregunta | Respuesta |
|----------|-----------|
| Decisión | Qué hora de llegada se le promete al cliente |
| Objetivo (Y) | Minutos desde que sale el pedido hasta que se entrega |
| Una fila es... | Un pedido entregado |
| Predictoras (X) | Distancia, cantidad de paquetes, si llueve, hora de salida |
| Momento | Justo cuando el repartidor sale |
| Línea base | El promedio de minutos de los pedidos anteriores |
| Error aceptable | Menos de 5 minutos en promedio |
| **No** se puede usar | Hora de entrega, calificación del cliente (se conocen después) |

Todo resumido en una frase:

> Predecir **[Y]** para cada **[fila]**, en el momento **[cuándo]**, usando **[X]**, para decidir **[acción]**.
> Será útil si supera a **[línea base]** y falla menos de **[error aceptable]**.

## Cuándo falla

- **Objetivo mal elegido:** predecir "minutos en ruta" cuando al cliente le importa el tiempo desde que pidió.
- **Fila ambigua:** si unas filas son pedidos y otras son rutas con varios pedidos, los promedios no significan nada.
- **El objetivo no es una cantidad:** "llegará tarde: sí o no" es clasificación, no regresión.
- **Los datos no se parecen al uso real:** entrenar con pedidos del centro y usarlo en zona rural.
- **Nadie usa el resultado:** un buen modelo que no cambia ninguna decisión no vale nada.

## Resumen

1. Primero la decisión, después el modelo.
2. Define Y, la fila, las X y el momento de la predicción antes de tocar los datos.
3. Sin línea base no puedes saber si el modelo es bueno.

## Practica

- Convierte "queremos gastar menos en energía" en una frase con la plantilla de arriba.
- Para ese caso, nombra una variable que **no** podrías usar por el momento de la predicción.

Ejercicio guiado: [1. Plantear el problema](../../ejercicios/01-plantear-el-problema.ipynb).
