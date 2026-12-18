"""Problema 3.36 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.6 por lazos.

El circuito del problema 3.6 (figura 3.55) por análisis de lazo: i1 a la izquierda (12 V, 4 Ω, 6 Ω) e i2 a la
derecha (6 Ω, 10 V, 2 Ω), en sentido horario. LTK: 10i1 − 6i2 = 12 y −6i1 + 8i2 = −10. Después vo = 6(i1 − i2);
I1, que baja por la fuente de 12 V, es −i1; I2 = i1 − i2 baja por el 6 Ω e I3 = i2 por el 2 Ω.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              i1     i2
    A = np.array([[4 + 6, -6],      # lazo 1
                  [-6,    6 + 2]])  # lazo 2: la fuente de 10 V se recorre de + a −
    # fmt: on
    b = np.array([12, -10])
    i1, i2 = np.linalg.solve(A, b)
    return {
        'vo [V]': 6 * (i1 - i2),
        'I1 [A]': -i1,
        'I2 [A]': i1 - i2,
        'I3 [A]': i2,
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
