"""Problema de práctica 6.15 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 240): una computadora analógica.

Diseño de un circuito que resuelva vo'' + 3vo' + 2vo = 4 cos 10t, con vo(0) = 2 V y vo'(0) = 0. El circuito de la
figura 6.41 (RC = 1 s) es un integrador que recibe vo'' y da −vo', otro que da vo (su capacitor cargado a 2 V), un
inversor que da vo' y otro que da −cos 10t, y un sumador de ganancias 2, 3 y 4 (resistores R/2, R/3 y R/4) que
entrega vo'' = 4 cos 10t − 3vo' − 2vo.

Aquí se calcula la solución exacta, que el circuito debe reproducir: raíces −1 y −2, y la particular
A cos 10t + B sen 10t, con −98A + 30B = 4 y −30A − 98B = 0. La netlist simula el circuito.

Respuesta del libro: la figura 6.41, con RC = 1 s.
"""

import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A, B = np.linalg.solve([[-98.0, 30.0], [-30.0, -98.0]], [4.0, 0.0])  # particular A cos 10t + B sen 10t
    # vo(0) = c1 + c2 + A = 2 y vo'(0) = −c1 − 2c2 + 10B = 0
    c1, c2 = np.linalg.solve([[1.0, 1.0], [-1.0, -2.0]], [2.0 - A, -10.0 * B])

    def vo(t):
        return c1 * math.exp(-t) + c2 * math.exp(-2 * t) + A * math.cos(10 * t) + B * math.sin(10 * t)

    resultado = {'A [V]': A, 'B [V]': B, 'c1 [V]': c1, 'c2 [V]': c2}
    resultado.update({f'vo({t:g} s) [V]': vo(t) for t in (0.5, 1.0, 2.0, 3.0)})
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
