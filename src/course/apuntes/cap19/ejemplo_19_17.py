"""Ejemplo 19.17 (Alexander y Sadiku, 3.ª ed., sección 19.9, p. 883): amplificador de emisor común.

Figura 19.59: transistor con hie = 1 kΩ, hre = 2.5·10⁻⁴, hfe = 50 y hoe = 20 µS; fuente de 3.2 mV con Rs = 0.8 kΩ y
carga RL = 1.2 kΩ. Las ecuaciones h, con V1 = Vs − Rs·I1 y V2 = −RL·I2, dan Av = V2/V1, Ai = I2/I1 y Zent; Zsal con la
fuente anulada. La ganancia desde la fuente es Vo/Vs = V2/Vs.

 Respuesta del libro: Av = −59.46, Ai = 48.83, Zent = 985.4 Ω, Zsal = 76.6 kΩ, Vo/Vs = −32.82, Vo = −105.02 mV
(corregido).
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
    red = ecuaciones_h([[1e3, 2.5e-4], [50, 20e-6]])
    V1, I1, V2, I2 = cargada(red, 3.2e-3, 800.0, 1200.0)  # Vs = 3.2 mV
    return {
        'Av': float(V2 / V1),
        'Ai': float(I2 / I1),
        'Zent [Ω]': float(V1 / I1),
        'Zsal [kΩ]': float(zsal(red, 800.0)) / 1e3,
        'Vo/Vs': float(V2 / 3.2e-3),
        'Vo [mV]': float(V2) * 1e3,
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
