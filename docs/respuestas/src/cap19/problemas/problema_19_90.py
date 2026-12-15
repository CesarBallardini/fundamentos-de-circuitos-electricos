"""Problema 19.90 (Alexander y Sadiku, 3.ª ed., sección 19.9): carga, ganancias y tensión de un transistor.

Transistor con hfe = 120, hie = 2 kΩ, hre = 10⁻⁴ y hoe = 20 µS; Zent = 1.5 kΩ; fuente de 4 mV con 600 Ω. a) Zent = hie
− hre·hfe·RL/(1 + hoe·RL) = 1500 es lineal en RL: 0.012·RL = 500·(1 + 2·10⁻⁵·RL). b) Av = V2/V1 y Ai = I2/I1 de la red
h cargada (I2 entra al colector, como en el libro); Zsal con la fuente anulada. c) La tensión en la carga.
"""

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
    hie, hre, hfe, hoe = 2e3, 1e-4, 120, 20e-6
    RL = (hie - 1500) / (hre * hfe - (hie - 1500) * hoe)  # de Zent = 1500 Ω
    red = ecuaciones_h([[hie, hre], [hfe, hoe]])
    V1, I1, V2, I2 = cargada(red, 4e-3, 600.0, RL)
    return {
        'a) RL [Ω]': RL,
        'b) Av': float(V2 / V1),
        'b) Ai': float(I2 / I1),
        'b) Zsal [Ω]': float(zsal(red, 600.0)),
        'c) Vcarga [V]': float(V2),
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
