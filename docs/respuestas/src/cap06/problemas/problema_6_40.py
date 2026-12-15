"""Problema 6.40 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión de un inductor con corriente trapezoidal.

Inductor de 5 mH con la corriente de la figura 6.66: sube a 10 A en 2 ms, se mantiene hasta 4 ms y baja a 0 en
6 ms. v = L di/dt con la pendiente del tramo de cada instante.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    t = [0.0, 2e-3, 4e-3, 6e-3]  # s
    i = [0.0, 10.0, 10.0, 0.0]  # A
    v = 5e-3 * np.diff(i) / np.diff(t)  # V en cada tramo
    return {'v(1 ms) [V]': float(v[0]), 'v(3 ms) [V]': float(v[1]), 'v(5 ms) [V]': float(v[2])}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
