"""Problema 3.9 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): supernodo con una fuente controlada por corriente.

Figura 3.58: 24 V (+ en S); 250 Ω de S a A (Ib, de S a A); 50 Ω de A a tierra; fuente controlada 60Ib (+ en A,
− en B) y 150 Ω de B a tierra. Supernodo A–B: (vA − 24)/250 + vA/50 + vB/150 = 0, con la restricción
vA − vB = 60Ib = 60(24 − vA)/250.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              vA            vB
    A = np.array([[1/250 + 1/50, 1/150],  # supernodo A–B
                  [1 + 60/250,   -1]])    # fuente controlada: vA − vB = 60 Ib
    # fmt: on
    b = np.array([24 / 250, 60 * 24 / 250])
    vA, vB = np.linalg.solve(A, b)
    return {
        'Ib [mA]': (24 - vA) / 250 * 1e3,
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
