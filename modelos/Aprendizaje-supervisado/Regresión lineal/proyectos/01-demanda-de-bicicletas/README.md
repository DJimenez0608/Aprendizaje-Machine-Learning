# Proyecto 1: ¿Cuántas bicicletas se alquilarán mañana?

Aquí no hay pasos. Hay un problema, unos datos y alguien que espera una solución. **Tú analizas, decides y justificas.**

## El problema

Un sistema de bicicletas públicas tiene dos quejas a la vez: días en los que no hay bicicletas y días en los que sobran
y hay personal sin nada que hacer. La jefa de operaciones te escribe:

> "Cada noche, al cerrar el día, decido cuántas bicicletas dejar listas y a cuánta gente citar para mañana. Mi regla es
> simple: **mañana será como hoy**. A veces funciona y a veces es un desastre, y no sé cuándo será cuál.
>
> Necesito algo mejor. Si no le gana a mi regla, no lo quiero. Si le gana, explícame por qué con palabras normales y
> dime cuándo **no** debo hacerle caso."

## Los datos

**Bike Sharing Dataset** (UCI, Washington D. C., 2011 y 2012), de Hadi Fanaee-T. Usa `day.csv`: 731 filas, una por día.
El total de alquileres es `cnt`.

- Página: <https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset>
- El zip trae un `Readme.txt` que explica cada columna.

```bash
mkdir -p datos
curl -L -o datos/bike.zip "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"
python3 -m zipfile -e datos/bike.zip datos/
```

Son datos reales y tienen trampas. No están señaladas.

## Condiciones

Solo tres, para que el resultado se pueda comparar y sea honesto:

1. **Prueba:** del 1 de julio de 2012 en adelante. Se usa una vez, con la solución ya elegida.
2. **Realismo:** solo puedes usar lo que se sabría la noche anterior.
3. **Justificación:** cada decisión importante lleva un porqué. Sirve la plantilla de
   [Criterio](../../../../../fundamentos/04-criterio.md#registro-de-decisiones).

Todo lo demás es tuyo: qué limpiar, qué variables crear, qué modelo usar, cómo validar, cómo organizar los archivos. La
regresión lineal es el punto de partida natural porque es lo que acabas de aprender, pero **vale lo que funcione**. Si
usas otra cosa, demuestra que la diferencia lo merece.

## Qué se entrega

- **La solución:** código que corre de principio a fin desde cero.
- **Una forma de usarla:** dar los datos de un día y recibir una predicción.
- **Una página para la jefa:** sin jerga. Qué propones, cuánto mejora su regla y cuándo no confiar.
- **Tu registro de decisiones:** incluido lo que probaste y **no** funcionó.

## Cómo saber si es buena

Referencia de error absoluto medio (MAE) en la prueba:

| Resultado | MAE |
|-----------|-----|
| La regla de la jefa | ≈ 840 |
| Le ganas | < 800 |
| Muy buen trabajo | ≈ 700 |
| Desconfía y revisa | < 300 |

El número solo es una parte. Tu solución debería aguantar estas preguntas:

- ¿Cómo sabes que funcionará el mes que viene y no solo en estos datos?
- ¿Qué es lo que más influye en la demanda? ¿Puedes decir que la **causa**?
- ¿En qué días falla más y por qué?
- ¿Qué error le sale más caro a la empresa, y lo tuviste en cuenta?
- ¿Qué tendría que pasar para que dejaras de usar el modelo?

## Si te atascas

Esto no te dice qué hacer, solo dónde leer según lo que te pase:

| Me pasa que... | Vuelve a |
|----------------|----------|
| No sé por dónde empezar | [Planteamiento](../../teoria/01-basico/01-planteamiento-del-problema.md) |
| No sé si puedo usar una columna | [Fuga de datos](../../teoria/02-evaluacion/07-fuga-de-datos.md) |
| Mi resultado es demasiado bueno | [Fuga de datos](../../teoria/02-evaluacion/07-fuga-de-datos.md) |
| Valida bien y en la prueba se hunde | [Validación](../../teoria/02-evaluacion/06-validacion-y-sobreajuste.md) |
| No le gano a la regla de la jefa | [Residuos](../../teoria/03-criterio/08-supuestos-y-residuos.md) e [Ingeniería de variables](../../teoria/03-criterio/10-ingenieria-de-variables.md) |
| Los pesos no tienen sentido | [Coeficientes](../../teoria/03-criterio/09-interpretacion-de-coeficientes.md) y [Regularización](../../teoria/03-criterio/11-regularizacion.md) |
| No sé cuánta seguridad transmitir | [Inferencia](../../teoria/03-criterio/12-inferencia-estadistica.md) |
| No sé si cambiar de modelo | [Cuándo usarla](../../teoria/03-criterio/13-cuando-usarla-y-cuando-no.md) |
| Funciona en el notebook y no fuera | [Pipelines](../../teoria/04-produccion/14-pipelines.md) y [Despliegue](../../teoria/04-produccion/15-despliegue.md) |

Si lo que falta es práctica y no lectura, repasa los [ejercicios](../../ejercicios/README.md).
