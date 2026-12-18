"""Problema 3.69 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección en kΩ y mA.

Figura 3.113, en kΩ, mS y mA: 20 mA que entran a v1; 2 kΩ de v1 y de v2 a tierra; 4 kΩ de v1 a v2 y de v2 a v3;
1 kΩ de v1 a v3; 5 mA de v3 a v2; 10 mA que entran a v3. G por inspección (en mS) y el vector de las corrientes
de fuente que entran a cada nodo (en mA).
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1             v2               v3
    A = np.array([[1/2 + 1/4 + 1, -1/4,            -1],        # nodo v1
                  [-1/4,          1/4 + 1/2 + 1/4, -1/4],      # nodo v2
                  [-1,            -1/4,            1 + 1/4]])  # nodo v3
    # fmt: on
    b = np.array([20, 5, 10 - 5])
    v1, v2, v3 = np.linalg.solve(A, b)
    return {
        'ecuaciones': (
            '1.75v1 − 0.25v2 − v3 = 20, −0.25v1 + v2 − 0.25v3 = 5, −v1 − 0.25v2 + 1.25v3 = 5 (conductancias en '
            'mS, corrientes en mA)'
        ),
        'v1 [V]': v1,
        'v2 [V]': v2,
        'v3 [V]': v3,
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
