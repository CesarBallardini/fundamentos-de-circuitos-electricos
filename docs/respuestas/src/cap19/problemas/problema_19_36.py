"""Problema 19.36 (Alexander y Sadiku, 3.ª ed., sección 19.4): ganancias de una red h con fuente y carga.

Figura 19.94: [h] = [16 Ω, 3; −2, 0.01 S]; fuente de 10 V con 4 Ω; carga de 25 Ω. Las incógnitas son V1, I1, V2 e I2;
las ecuaciones, las dos de h, V1 = 10 − 4·I1 y V2 = −25·I2.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    h11, h12, h21, h22 = 16.0, 3.0, -2.0, 0.01
    # fmt: off
    #              V1   I1    V2    I2
    A = np.array([[1.0, -h11, -h12, 0.0],   # V1 = h11·I1 + h12·V2
                  [0.0, -h21, -h22, 1.0],   # I2 = h21·I1 + h22·V2
                  [1.0, 4.0,  0.0,  0.0],   # V1 + 4·I1 = 10
                  [0.0, 0.0,  1.0,  25.0]])  # V2 + 25·I2 = 0
    # fmt: on
    V1, I1, V2, I2 = np.linalg.solve(A, [0.0, 0.0, 10.0, 0.0])
    return {
        'a) V2/V1': float(V2 / V1),
        'b) I2/I1': float(I2 / I1),
        'c) I1/V1 [S]': float(I1 / V1),
        'd) V2/I1 [Ω]': float(V2 / I1),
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
