# Aprendizaje de Machine Learning

Apuntes, ejercicios y proyectos para **ejercer** ML: primero se usa la librería, después se entiende qué hizo y pronto se
resuelve un problema real.

## Cómo está organizado

| Carpeta | Para qué |
|---------|----------|
| [`fundamentos/`](fundamentos/README.md) | Consulta rápida: herramientas, datos, criterio y matemáticas |
| `modelos/` | Un modelo por carpeta, siempre con las mismas partes |

Dentro de cada modelo:

| Parte | Qué contiene |
|-------|--------------|
| `teoria/` | Conceptos, con ejemplos en scikit-learn |
| `ejercicios/` | Práctica corta y guiada |
| `proyectos/` | Un problema abierto, sin pasos |
| `a-fondo/` | Fórmulas y código desde cero, dentro de teoría y ejercicios. **Siempre opcional** |

## Ruta

1. **[Regresión lineal](modelos/Aprendizaje-supervisado/Regresión%20lineal/ejercicios/README.md)**: ejercicios 1 a 5 y
   luego el proyecto. ← aquí voy
2. **Clasificación** con regresión logística: predecir sí o no, y sus métricas.
3. **Árboles, random forest y gradient boosting** (XGBoost, LightGBM): muy usados con datos en tablas.
4. **SQL y despliegue básico**: sacar los datos de donde viven y poner el modelo en uso.

Del 2 en adelante todavía no hay material: se crea al llegar.

## Reglas para los modelos nuevos

- El primer ejemplo de código usa la librería. Lo que ocurre por dentro se explica después, con intuición y gráficas.
- Las fórmulas solo aparecen en la ruta principal si ayudan a tomar una decisión. El resto va en `a-fondo/`.
- El proyecto se empieza cuanto antes; lo avanzado se estudia cuando el proyecto lo pide.
