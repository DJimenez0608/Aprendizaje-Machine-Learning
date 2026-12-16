# Ejercicios de regresión lineal

Nueve ejercicios cortos y guiados que recorren toda la teoría. Aquí se aprende **con ayuda**; en
[`../proyectos/`](../proyectos/01-demanda-de-bicicletas/README.md) se resuelve **sin ella**.

| # | Ejercicio | Teoría que cubre |
|---|-----------|------------------|
| 1 | [Plantear el problema](01-plantear-el-problema.ipynb) | [01](../teoria/01-basico/01-planteamiento-del-problema.md) · [13](../teoria/03-criterio/13-cuando-usarla-y-cuando-no.md) |
| 2 | [La recta a mano](02-la-recta-a-mano.ipynb) | [00](../teoria/00-matematicas-de-apoyo.md) · [02](../teoria/01-basico/02-modelo-y-minimos-cuadrados.md) |
| 3 | [Descenso del gradiente](03-descenso-del-gradiente.ipynb) | [00](../teoria/00-matematicas-de-apoyo.md) · [03](../teoria/01-basico/03-descenso-del-gradiente.md) |
| 4 | [Limpiar sin hacer trampa](04-limpiar-sin-hacer-trampa.ipynb) | [04](../teoria/01-basico/04-preparacion-de-datos.md) · [07](../teoria/02-evaluacion/07-fuga-de-datos.md) |
| 5 | [Medir y validar](05-medir-y-validar.ipynb) | [05](../teoria/02-evaluacion/05-metricas.md) · [06](../teoria/02-evaluacion/06-validacion-y-sobreajuste.md) |
| 6 | [Leer residuos y crear variables](06-leer-residuos-y-crear-variables.ipynb) | [08](../teoria/03-criterio/08-supuestos-y-residuos.md) · [10](../teoria/03-criterio/10-ingenieria-de-variables.md) |
| 7 | [Regularización](07-regularizacion.ipynb) | [11](../teoria/03-criterio/11-regularizacion.md) |
| 8 | [Explicar el modelo](08-explicar-el-modelo.ipynb) | [09](../teoria/03-criterio/09-interpretacion-de-coeficientes.md) · [12](../teoria/03-criterio/12-inferencia-estadistica.md) |
| 9 | [Del notebook al mundo real](09-del-notebook-al-mundo-real.ipynb) | [14](../teoria/04-produccion/14-pipelines.md) · [15](../teoria/04-produccion/15-despliegue.md) · [16](../teoria/04-produccion/16-monitoreo.md) |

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
