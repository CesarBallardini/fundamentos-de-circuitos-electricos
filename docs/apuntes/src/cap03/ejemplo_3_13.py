"""Ejemplo 3.13 (Alexander y Sadiku, 3.ª ed., sección 3.9, pp. 111–112): transistor con un divisor en la base.

Circuito de la figura 3.43: fuente de 2 V y 100 kΩ hasta la base; 200 kΩ de la base a la referencia; colector por
1 kΩ a una fuente de 16 V; emisor en la referencia. β = 150 y VBE = 0.7 V.

Planteo del libro (método 1, análisis de lazo): lazo 1, −2 + 100k·I1 + 200k(I1 − I2) = 0; lazo 2, que pasa por
la base y el emisor, 200k(I2 − I1) + VBE = 0; así I2 = IB. En el colector, IC = βIB y vo = 16 − 1k·IC.

Respuesta del libro: I1 = 13 μA, I2 = IB = 9.5 μA, vo = 14.575 V.
"""

import sys

import numpy as np


def resolver():
    """Plantea el sistema A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              I1             I2
    A = np.array([[100e3 + 200e3, -200e3],  # lazo 1: −2 + 100k I1 + 200k(I1 − I2) = 0
                  [-200e3,        200e3]])  # lazo 2: 200k(I2 − I1) + VBE = 0
    # fmt: on
    b = np.array([2, -0.7])
    I1, I2 = np.linalg.solve(A, b)
    vo = 16 - 1e3 * 150 * I2  # lazo 3: IC = β IB = 150 I2
    return {
        'I1 [μA]': I1 * 1e6,
        'I2 [μA]': I2 * 1e6,
        'vo [V]': vo,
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
