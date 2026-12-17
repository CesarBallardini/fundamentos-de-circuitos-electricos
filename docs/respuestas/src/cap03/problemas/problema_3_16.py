"""Problema 3.16 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): conductancias y un supernodo controlado.

Figura 3.65, con conductancias en siemens: 2 A que entran a v1; 1 S de v1 a tierra; 2 S de v1 a v3; fuente
controlada 2vo (+ en v1, − en v2); 4 S de v2 a tierra (vo = v2); 8 S de v2 a v3; 13 V (+ en v3). Así v3 = 13 V y
el supernodo v1–v2 cumple v1 − v2 = 2v2: LCK en el supernodo,
v1 + 2(v1 − v3) + 4v2 + 8(v2 − v3) = 2.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    v3 = 13  # fuente de 13 V
    # fmt: off
    #              v1     v2
    A = np.array([[1 + 2, 4 + 8],  # supernodo v1–v2
                  [1,     -3]])    # fuente controlada: v1 − v2 = 2v2
    # fmt: on
    b = np.array([2 + (2 + 8) * v3, 0])
    v1, v2 = np.linalg.solve(A, b)
    return {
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
