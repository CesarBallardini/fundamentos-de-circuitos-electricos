"""Ejemplo 1.10 (Alexander y Sadiku, 3.ª ed., sección 1.8, pp. 21–22): corriente por el resistor de 8 Ω.

Circuito de la figura 1.20: fuente de 5 V (+ arriba, nodo a), resistor de 2 Ω de a al nodo 1, resistor de 8 Ω del
nodo 1 a tierra, resistor de 4 Ω del nodo 1 al nodo b y fuente de 3 V con su + abajo (tierra) y su − en b.

Planteo por análisis de lazo (el libro lo menciona como alternativa al nodal): iA en el lazo izquierdo e iB en el
derecho, ambas en sentido horario. La corriente que baja por el resistor de 8 Ω es iA − iB; las corrientes que el
libro usa en su verificación son i1 = −iA (del nodo 1 hacia la fuente de 5 V) e i3 = iB (del nodo 1 hacia b). La
suma de las potencias absorbidas por los cinco elementos es cero.

Respuesta del libro: i8 = 0.25 A, v1 = 2 V; i1 = −1.5 A e i3 = 1.25 A.
"""

import sys

import numpy as np
from scipy import linalg


def resolver():
    """Plantea el sistema de lazos A·x = b, lo resuelve y devuelve las magnitudes, con la unidad en la clave."""
    # fmt: off
    #              iA      iB
    A = np.array([[2 + 8, -8.0],     # lazo A: −5 + 2·iA + 8(iA − iB) = 0
                  [-8.0,   8 + 4]])  # lazo B: 8(iB − iA) + 4·iB − 3 = 0
    # fmt: on
    b = np.array([5.0, 3.0])
    i_a, i_b = linalg.solve(A, b)
    i8 = i_a - i_b
    potencias = [
        2 * i_a**2,  # R 2 Ω
        8 * i8**2,  # R 8 Ω
        4 * i_b**2,  # R 4 Ω
        5 * (-i_a),  # fuente de 5 V: iA sale por su terminal +
        3 * (-i_b),  # fuente de 3 V: iB entra por su terminal − (arriba)
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {'i8 [A]': i8, 'v1 [V]': 8 * i8, 'i1 [A]': -i_a, 'i3 [A]': i_b, 'suma de potencias absorbidas [W]': suma}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
