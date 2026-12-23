"""Autocorrección de los ejercicios.

Contiene las respuestas: si lo lees antes de intentarlo, te quitas la mitad del aprendizaje.
"""

import numpy as np

ESPERADO = {
    '1.1': ['otra', 'regresion', 'ninguno', 'otra', 'regresion'],
    '1.2': ['precio', 'un apartamento arrendado'],
    '1.3': ['comision', 'dias_publicado'],
    '1.4': 0.5959,
    '2.1': 1180.198,
    '2.2': 11.2934,
    '2.3': [377.9222, 359.1653],
    '2.4': 170.1328,
    '2.5': 11,
    '3.1': [7, 20, 4],
    '3.2': [360, 144.0, 4],
    '3.3': ['comision', 'dias_publicado'],
    '3.4': 'id',
    '3.5': 78.5,
    '3.6': [78.3926, 74.5],
    '3.7': ['zona_norte', 'zona_occidente', 'zona_sur'],
    '3.8': 'centro',
    '3.9': 172.1868,
    '4.1': [140.0, 228.0351],
    '4.2': 0.74,
    '4.3': 100.0,
    '4.4': 386.1852,
    '4.5': 156.3431,
    '4.6': [3, 2],
    '4.7': ['KFold', 'TimeSeriesSplit', 'GroupKFold'],
    '4.8': 157.0175,
    '5.1': ['embudo', 'bien', 'curva'],
    '5.2': 156.0231,
    '5.3': 126.0103,
    '5.4': 92.3672,
    '5.5': False,
    '5.6': [10.0, 20.0, 30.0, 40.0, 50.0],
    '5.7': [20.0, 30.0, 40.0],
    '6.1': [105.3977, 237.0786],
    '6.2': 'sobreajuste',
    '6.3': 10,
    '6.4': [0, 17],
    '6.5': 14,
    '7.1': [240.8522, 202.3009, 111.9435],
    '7.2': [297.8287, 308.5923, 0.7293, 117.4319],
    '7.3': [-30.7756, 49.4457],
    '7.4': False,
    '7.5': [779.0, 1542.0],
    '7.6': [393.2123, 1.0143],
    '8.1': 156.9922,
    '8.2': ['regresion__alpha'],
    '8.3': 156.3089,
    '8.4': True,
    '8.5': [1156, 1248.0, 1248.0],
    '8.6': [160.59, 190.77, 329.93, 342.64],
    '8.7': ['normal', 'calidad', 'relacion', 'datos'],
    # Ejercicios de a-fondo/
    'A1.1': [20000.0, 1000.0],
    'A1.2': [20.0, 80.0],
    'A1.3': [680.0, 880.0, 1080.0, 1280.0, 1480.0],
    'A1.4': [20.0, -30.0, 20.0, -30.0, 20.0],
    'A1.5': 600.0,
    'A1.6': [[1.0, 30.0], [1.0, 40.0], [1.0, 50.0], [1.0, 60.0], [1.0, 70.0]],
    'A1.7': [80.0, 20.0],
    'A1.8': 1180.0,
    'A1.9': 50.0,
    'A2.1': [-116000.0, -2160.0],
    'A2.2': [11.6, 0.216],
    'A2.3': [-1.4142, -0.7071, 0.0, 0.7071, 1.4142],
    'A2.4': [282.8427, 1080.0],
    'A2.5': [20.0, 80.0],
    'A2.6': [0.005, 0.1, 1.02],
}


def _limpiar(valor):
    if hasattr(valor, "tolist"):
        valor = valor.tolist()
    if isinstance(valor, (list, tuple)):
        return [_limpiar(v) for v in valor]
    return valor.strip().lower() if isinstance(valor, str) else valor


def _sin_resolver(valor):
    if isinstance(valor, list):
        return any(_sin_resolver(v) for v in valor)
    return valor is ... or valor is None


def _coincide(valor, esperado):
    if isinstance(esperado, bool):
        return valor is esperado
    if isinstance(esperado, str):
        return valor == esperado
    if isinstance(esperado, list) and any(isinstance(e, str) for e in esperado):
        if not isinstance(valor, list) or len(valor) != len(esperado):
            return False
        return all(_coincide(v, e) for v, e in zip(valor, esperado))
    valor, esperado = np.asarray(valor, dtype=float), np.asarray(esperado, dtype=float)
    return valor.shape == esperado.shape and np.allclose(valor, esperado, rtol=0.01, atol=0.01)


# En estas preguntas el orden de la lista no importa
SIN_ORDEN = {"1.3", "3.3", "3.7"}


def revisar(clave, valor):
    """Compara tu respuesta con la esperada (tolera diferencias de redondeo)."""
    valor, esperado = _limpiar(valor), _limpiar(ESPERADO[clave])
    if _sin_resolver(valor):
        print(f"⬜ {clave}: sin resolver")
        return
    if clave in SIN_ORDEN and isinstance(valor, list):
        valor, esperado = sorted(map(str, valor)), sorted(esperado)
    try:
        bien = _coincide(valor, esperado)
    except (TypeError, ValueError):
        bien = False
    print(f"✅ {clave}: correcto" if bien else f"❌ {clave}: todavía no. Relee el paso o abre la pista.")
