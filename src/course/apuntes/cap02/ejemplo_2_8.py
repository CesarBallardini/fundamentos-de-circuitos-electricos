"""Ejemplo 2.8 (Alexander y Sadiku, 3.ª ed., sección 2.4): ley de Ohm y leyes de Kirchhoff.

Circuito de la figura 2.27: fuente de 30 V (+ arriba), resistor de 8 Ω hasta el nodo a (corriente i1) y, de a a la
referencia, los resistores de 3 Ω (i2) y 6 Ω (i3) en paralelo.

Planteo por lazos: iA en el lazo 1 (fuente, 8 Ω y 3 Ω) e iB en el lazo 2 (3 Ω y 6 Ω), ambas horarias. Entonces
i1 = iA, i2 = iA − iB, i3 = iB. La suma de las potencias absorbidas por los cuatro elementos es cero.

Respuesta del libro: i1 = 3 A, i2 = 2 A, i3 = 1 A, v1 = 24 V, v2 = v3 = 6 V (el libro imprime "6 A" por errata de
unidad).
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema de lazos A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              iA      iB
    A = np.array([[8 + 3, -3.0],     # lazo 1: −30 + 8·iA + 3(iA − iB) = 0
                  [-3.0,   3 + 6]])  # lazo 2: 3(iB − iA) + 6·iB = 0
    # fmt: on
    b = np.array([30.0, 0.0])
    i_a, i_b = linalg.solve(A, b)
    i1, i2, i3 = i_a, i_a - i_b, i_b
    potencias = [
        8 * i1**2,  # R 8 Ω
        3 * i2**2,  # R 3 Ω
        6 * i3**2,  # R 6 Ω
        30 * (-i1),  # fuente de 30 V: i1 sale por su terminal +
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'v1 [V]': 8 * i1,
        'v2 [V]': 3 * i2,
        'v3 [V]': 6 * i3,
        'suma de potencias absorbidas [W]': suma,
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
