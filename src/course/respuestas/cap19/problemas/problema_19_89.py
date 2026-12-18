"""Problema 19.89 (Alexander y Sadiku, 3.ª ed., sección 19.9): ganancia de tensión de un transistor.

Transistor con hie = 2640 Ω, hre = 2.6·10⁻⁴, hfe = 72 y hoe = 16 µS, con RL = 100 kΩ. Av = V2/V1 de la red h cargada,
−hfe·RL/(hie + Δh·RL); en decibeles, 20·log10|Av|.
"""

import math
import sys

import numpy as np


def ecuaciones_h(h):
    """Las dos ecuaciones de una red h como filas de coeficientes de (V1, I1, V2, I2), igualadas a 0."""
    return [[1, -h[0][0], -h[0][1], 0], [0, -h[1][0], -h[1][1], 1]]


def cargada(red, vs, zs, zl):
    """(V1, I1, V2, I2) de la red con la fuente vs y zs en el puerto 1 y la carga zl en el puerto 2."""
    return np.linalg.solve([*red, [1, zs, 0, 0], [0, 0, 1, zl]], [0, 0, vs, 0])


def zsal(red, zs):
    """Impedancia vista desde el puerto 2 con la fuente anulada (zs en el puerto 1): V2 con 1 A en el puerto 2."""
    return np.linalg.solve([*red, [1, zs, 0, 0], [0, 0, 0, 1]], [0, 0, 0, 1])[2]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V1, I1, V2, I2 = cargada(ecuaciones_h([[2640, 2.6e-4], [72, 16e-6]]), 1.0, 0.0, 100e3)
    Av = float(V2 / V1)
    return {
        'Av': Av,
        'ganancia [dB]': 20 * math.log10(abs(Av)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
