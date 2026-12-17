"""Problema 3.37 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.8 por lazos.

El circuito del problema 3.8 (figura 3.57) por análisis de lazo: i1 a la izquierda (2 Ω, 3 Ω, 3 V y 1 Ω) e i2 a
la derecha (3 V y 1 Ω, 5 Ω, 4vo); vo = −2i1 porque i1 sube por el 2 Ω. LTK con la fuente controlada escrita con
las corrientes de lazo: 6i1 − i2 = −3 y −9i1 + 6i2 = 3.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1         i2
    A = np.array([[2 + 3 + 1, -1],      # lazo 1
                  [-1 - 4*2,  1 + 5]])  # lazo 2: 4vo = −8 i1
    # fmt: on
    b = np.array([-3, 3])
    i1, i2 = np.linalg.solve(A, b)
    return {
        'vo [V]': -2 * i1,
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
