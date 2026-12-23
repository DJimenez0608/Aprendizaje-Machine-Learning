# Ejercicios de regresión lineal

Ejercicios cortos y guiados con las librerías que se usan en el trabajo. Aquí se aprende **con ayuda**; en el
[proyecto](../proyectos/01-demanda-de-bicicletas/README.md) se resuelve **sin ella**.

## La ruta

**1. Antes del proyecto,** en orden:

| # | Ejercicio | Teoría que cubre |
|---|-----------|------------------|
| 1 | [Plantear el problema](01-plantear-el-problema.ipynb) | [01](../teoria/01-basico/01-planteamiento-del-problema.md) · [13](../teoria/03-criterio/13-cuando-usarla-y-cuando-no.md) |
| 2 | [Tu primer modelo](02-tu-primer-modelo.ipynb) | [02](../teoria/01-basico/02-entrenar-un-modelo.md) · [03](../teoria/01-basico/03-como-aprende-el-modelo.md) |
| 3 | [Limpiar sin hacer trampa](03-limpiar-sin-hacer-trampa.ipynb) | [04](../teoria/01-basico/04-preparacion-de-datos.md) · [07](../teoria/02-evaluacion/07-fuga-de-datos.md) |
| 4 | [Medir y validar](04-medir-y-validar.ipynb) | [05](../teoria/02-evaluacion/05-metricas.md) · [06](../teoria/02-evaluacion/06-validacion-y-sobreajuste.md) |
| 5 | [Leer residuos y crear variables](05-leer-residuos-y-crear-variables.ipynb) | [08](../teoria/03-criterio/08-supuestos-y-residuos.md) · [10](../teoria/03-criterio/10-ingenieria-de-variables.md) |

**2. El [proyecto](../proyectos/01-demanda-de-bicicletas/README.md).** Empiézalo al terminar el 5.

**3. Durante el proyecto,** cuando lo necesites:

| # | Ejercicio | Hazlo cuando... | Teoría que cubre |
|---|-----------|-----------------|------------------|
| 6 | [Regularización](06-regularizacion.ipynb) | Tengas muchas variables o veas sobreajuste | [11](../teoria/03-criterio/11-regularizacion.md) |
| 7 | [Explicar el modelo](07-explicar-el-modelo.ipynb) | Debas justificar el resultado ante alguien | [09](../teoria/03-criterio/09-interpretacion-de-coeficientes.md) · [12](../teoria/03-criterio/12-inferencia-estadistica.md) |
| 8 | [Del notebook al mundo real](08-del-notebook-al-mundo-real.ipynb) | Quieras que otra persona use tu modelo | [14](../teoria/04-produccion/14-pipelines.md) · [15](../teoria/04-produccion/15-despliegue.md) · [16](../teoria/04-produccion/16-monitoreo.md) |

**Opcional: [a fondo](a-fondo/).** Las cuentas por dentro, con NumPy. No hace falta para nada de lo anterior.

| Ejercicio | Teoría |
|-----------|--------|
| [La recta a mano](a-fondo/01-la-recta-a-mano.ipynb) | [Matemáticas de apoyo](../teoria/a-fondo/matematicas-de-apoyo.md) · [Mínimos cuadrados](../teoria/a-fondo/minimos-cuadrados.md) |
| [Descenso del gradiente](a-fondo/02-descenso-del-gradiente.ipynb) | [Descenso del gradiente](../teoria/a-fondo/descenso-del-gradiente.md) |

## Cómo se usan

1. Lee la teoría que indica el ejercicio.
2. Ejecuta las celdas **en orden**. Las que dicen "resuelto" son para leerlas con calma.
3. Reemplaza cada `...` y ejecuta. `revisar` responde ⬜ (sin resolver), ✅ o ❌.
4. Si te atascas, abre la 💡 pista. Si sigue sin salir, vuelve a la teoría.
5. En ✍️ **Explica**, escribe tu respuesta **antes** de abrir la comparación. Es la parte más importante: si no puedes
   explicarlo, todavía no lo sabes.

Si una celda da error porque dejaste un `...` más arriba, es normal: resuelve primero el paso anterior.

## Preparar el entorno

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas matplotlib scikit-learn statsmodels jupyter
jupyter lab
```

## Los datos

Los archivos de `datos/` son **inventados** para practicar: no describen arriendos reales. Los precios están en miles de
pesos al mes.
