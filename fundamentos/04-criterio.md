# Criterio

[← Índice](README.md)

## ¿De verdad hace falta ML?

**Probablemente sí**, si:

- Hay un patrón, pero es difícil escribirlo como reglas.
- Hay datos suficientes y representativos.
- Equivocarse a veces es tolerable (o hay revisión humana).
- El patrón se mantiene razonablemente en el tiempo.

**Probablemente no**, si:

- Una regla, una fórmula o una consulta SQL lo resuelve.
- No hay datos ni forma de conseguirlos.
- Se necesita acertar el 100 % o explicar cada decisión con exactitud.
- Nadie va a actuar distinto según el resultado.

> Empieza siempre con una **línea base** simple (predecir el promedio, la clase más común o una regla manual).
> Si el modelo no la supera, no está aportando.

## De una necesidad a un problema de ML

1. **¿Qué decisión se quiere mejorar?**
2. **¿Qué tiene que producir el sistema?** Define la entrada y la salida.
3. **¿Existen ejemplos con la respuesta correcta?**
4. **¿Qué datos habrá disponibles en el momento de predecir?**
5. **¿Cómo se mide el éxito?** En términos del negocio y del modelo.
6. **¿Cuánto cuesta cada tipo de error?**

| La necesidad es... | Tipo de problema | ¿Tiene respuestas? |
|--------------------|------------------|--------------------|
| Estimar una cantidad (precio, demanda) | Regresión | Sí (supervisado) |
| Elegir una categoría (spam / no spam) | Clasificación | Sí (supervisado) |
| Descubrir grupos (tipos de clientes) | Agrupamiento | No (no supervisado) |
| Resumir muchas variables en pocas | Reducción de dimensionalidad | No (no supervisado) |
| Detectar casos raros (fraude) | Detección de anomalías | A veces |
| Aprender actuando y recibiendo premios | Aprendizaje por refuerzo | Recompensas |

**Ejemplo:** "queremos perder menos clientes" → *predecir qué clientes se irán en los próximos 30 días*
(clasificación), para ofrecerles algo antes de que se vayan.

## Sesgos y calidad de los datos

Un modelo aprende lo que hay en los datos, incluidos sus errores e injusticias.

| Sesgo | Qué pasa | Ejemplo |
|-------|----------|---------|
| De selección | La muestra no representa a la población | Encuestar solo por internet |
| Histórico | Los datos reflejan decisiones injustas del pasado | Contrataciones que favorecían a un grupo |
| De medición | Se mide mal, o peor para unos grupos | Un sensor descalibrado |
| De supervivencia | Solo se ven los casos que "sobrevivieron" | Analizar solo empresas que siguen abiertas |
| De etiquetado | Quien etiqueta introduce su criterio | Dos personas clasifican distinto lo mismo |

**Revisión de calidad:**

- [ ] **Completos:** ¿faltan datos o grupos enteros?
- [ ] **Correctos:** ¿hay valores imposibles?
- [ ] **Consistentes:** ¿mismas unidades y formatos? ("Bogotá" y "bogota")
- [ ] **Actuales:** ¿reflejan la situación de hoy?
- [ ] **Representativos:** ¿se parecen a los casos donde se usará el modelo?
- [ ] **Permitidos:** ¿se pueden usar? ¿Hay datos personales?

> Quitar la columna sensible (género, raza) no basta: otras variables, como el barrio, pueden revelarla.
> Revisa los resultados **por grupo**.

## Reproducibilidad

Que otra persona (o tú en seis meses) pueda obtener el mismo resultado.

- [ ] Fijar las semillas aleatorias (`random_state=42`, `np.random.default_rng(42)`).
- [ ] Guardar las versiones de las librerías (`requirements.txt`).
- [ ] No editar los datos originales: transformar con código y guardar en otro archivo.
- [ ] Anotar de dónde salieron los datos y cuándo.
- [ ] Ejecutar el notebook de principio a fin antes de darlo por terminado.
- [ ] Versionar el código con Git.

## Registro de decisiones

Una entrada corta por cada decisión importante:

```markdown
### Fecha - Título de la decisión
- **Contexto:** qué problema había.
- **Opciones:** qué alternativas consideré.
- **Decisión:** qué elegí.
- **Motivo:** por qué.
- **Resultado:** qué pasó (se completa después).
```
