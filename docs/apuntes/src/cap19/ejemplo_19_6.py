"""Ejemplo 19.6 (Alexander y Sadiku, 3.ª ed., sección 19.4, p. 861): equivalente de Thevenin a la salida de una red h.

Figura 19.25: [h] = [1 kΩ, −2; 10, 200 µS], con una fuente de 60 V y 40 Ω en el puerto 1. Con la salida abierta, I2 =
0, y las ecuaciones h con V1 = 60 − 40·I1 dan VTh = V2; con la fuente anulada y 1 A en el puerto 2, ZTh = V2. Es la
fórmula ZTh = (h11 + 40)/(Δh + 40·h22).

 Respuesta del libro: ZTh = 51.46 Ω, VTh = −29.69 V.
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
    red = ecuaciones_h([[1e3, -2], [10, 200e-6]])
    VTh = np.linalg.solve([*red, [1, 40, 0, 0], [0, 0, 0, 1]], [0, 0, 60, 0])[2]  # salida abierta (I2 = 0)
    return {
        'ZTh [Ω]': float(zsal(red, 40.0)),
        'VTh [V]': float(VTh),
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
