"""Problema 3.19 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres nodos con fuentes de corriente.

Figura 3.68: 5 A que entran a v1; 4 Ω de v1 a tierra; 8 Ω de v1 a v2; 2 Ω de v2 a tierra; 4 Ω de v2 a v3; una
fuente de 3 A de v1 a v3 y 2 Ω de v1 a v3; de v3 baja 8 Ω en serie con 12 V (+ arriba). LCK en los tres nodos.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              v1               v2               v3
    A = np.array([[1/4 + 1/8 + 1/2, -1/8,            -1/2],              # nodo v1
                  [-1/8,            1/8 + 1/2 + 1/4, -1/4],              # nodo v2
                  [-1/2,            -1/4,            1/4 + 1/2 + 1/8]])  # nodo v3
    # fmt: on
    b = np.array([5 - 3, 0, 3 + 12 / 8])
    v1, v2, v3 = np.linalg.solve(A, b)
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
