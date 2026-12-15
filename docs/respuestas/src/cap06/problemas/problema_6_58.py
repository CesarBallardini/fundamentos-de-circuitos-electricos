"""Problema 6.58 (Alexander y Sadiku, 3.ª ed., sección 6.5): tensión de un inductor con corriente triangular.

Inductor de 3 H recorrido por la corriente triangular de la figura 6.80: de 0 a 2 A y vuelta, con período de 2 s,
hasta 6 s (pendientes de ±2 A/s). v = L di/dt con la pendiente de cada tramo.
"""

import sys

import numpy as np


def numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    return f'{x:.4g}'.replace('-', '−')


def tramos(limites, valores, unidad_t='ms', escala_t=1e3):
    """Texto de una función constante por tramos: «20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms»."""
    partes = []
    for t0, t1, v in zip(limites[:-1], limites[1:], valores, strict=True):
        partes.append(f'{numero(v)} en {numero(t0 * escala_t)} < t < {numero(t1 * escala_t)} {unidad_t}')
    return '; '.join(partes)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    t = [0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0]  # s
    i = [0.0, 2.0, 0.0, 2.0, 0.0, 2.0, 0.0]  # A
    v = 3.0 * np.diff(i) / np.diff(t)  # V en cada tramo
    return {'v(t) [V]': tramos(t, v, 's', 1.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
