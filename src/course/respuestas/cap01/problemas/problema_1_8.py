"""Problema 1.8 (Alexander y Sadiku, 3.ª ed., sección 1.3): carga total con una corriente en rampa y meseta.

Figura 1.25: la corriente sube linealmente de 0 a 10 mA en 1 ms, se mantiene en 10 mA hasta 2 ms y luego es nula.
La carga es el área bajo i(t), que la regla del trapecio da exacta porque la curva es poligonal.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    T = [0.0, 1e-3, 2e-3]  # s
    i = [0.0, 10e-3, 10e-3]  # A
    return {'q [μC]': float(np.trapezoid(i, T)) * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
