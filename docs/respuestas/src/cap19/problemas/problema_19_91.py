"""Problema 19.91 (Alexander y Sadiku, 3.ª ed., sección 19.9): ganancias e impedancias de un transistor.

Figura 19.130: transistor con hfe = 80, hie = 1.2 kΩ, hre = 1.5·10⁻⁴ y hoe = 20 µS; Rs = 2 kΩ y RL = 2.4 kΩ. Ecuaciones
h con V1 = Vs − 2000·I1 y V2 = −2400·I2; la ganancia pedida es desde la fuente, Vo/Vs, y la corriente Io baja por la
carga (Io = −I2). Zsal con Vs anulada.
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
    red = ecuaciones_h([[1.2e3, 1.5e-4], [80, 20e-6]])
    V1, I1, V2, I2 = cargada(red, 1.0, 2e3, 2.4e3)  # Vs = 1 V
    return {
        'a) Av = Vo/Vs': float(V2),
        'b) Ai = Io/Ii': float(-I2 / I1),
        'c) Zent [Ω]': float(V1 / I1),
        'd) Zsal [Ω]': float(zsal(red, 2e3)),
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
