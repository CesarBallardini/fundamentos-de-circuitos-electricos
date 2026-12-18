"""Problema 3.35 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.5 por lazos.

El circuito del problema 3.5 (figura 3.54) por análisis de lazo: i1 en la ventana izquierda (30 V, 2 kΩ, 20 V,
5 kΩ) e i2 en la derecha (20 V, 5 kΩ, 4 kΩ), ambas en sentido horario. LTK en los dos lazos y vo = 4k·i2.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1         i2
    A = np.array([[2e3 + 5e3, -5e3],        # lazo 1
                  [-5e3,      5e3 + 4e3]])  # lazo 2
    # fmt: on
    b = np.array([30 - 20, 20])
    i1, i2 = np.linalg.solve(A, b)
    return {
        'vo [V]': 4e3 * i2,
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
