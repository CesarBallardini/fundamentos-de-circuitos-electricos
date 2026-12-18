"""Problema 19.56 (Alexander y Sadiku, 3.ª ed., sección 19.6): ganancia de tensión de una red h con fuente y carga.

Figura 19.107: fuente con 1 kΩ, red h = [500 Ω, 10⁻⁴; 100, 2·10⁻⁶ S] y carga de 2 kΩ. Con Vs = 1 V, las incógnitas son
V1, I1, V2 e I2; las ecuaciones, las dos de h, V1 = 1 − 1000·I1 y V2 = −2000·I2. Vo/Vs es V2.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    h11, h12, h21, h22 = 500.0, 1e-4, 100.0, 2e-6
    # fmt: off
    #              V1   I1      V2    I2
    A = np.array([[1.0, -h11,   -h12, 0.0],      # V1 = h11·I1 + h12·V2
                  [0.0, -h21,   -h22, 1.0],      # I2 = h21·I1 + h22·V2
                  [1.0, 1000.0, 0.0,  0.0],      # V1 + 1000·I1 = Vs = 1
                  [0.0, 0.0,    1.0,  2000.0]])  # V2 + 2000·I2 = 0
    # fmt: on
    V1, I1, V2, I2 = np.linalg.solve(A, [0.0, 0.0, 1.0, 0.0])
    return {
        'Vo/Vs': float(V2),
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
