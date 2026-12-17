"""Ejemplo 6.15 (Alexander y Sadiku, 3.ª ed., sección 6.6, pp. 237–240): una computadora analógica de segundo orden.

Circuito que resuelve vo'' + 2vo' + vo = 10 sen 4t con vo(0) = −4 V y vo'(0) = 1 V/s (figura 6.40, con la
fuente −10 sen 4t de la parte a). Aquí se calcula la solución exacta, que el circuito debe reproducir: la raíz
doble −1 da (c1 + c2·t)e^(−t), y la particular A sen 4t + B cos 4t cumple −15A − 8B = 10 y 8A − 15B = 0; c1 y c2
resultan de las condiciones iniciales. La netlist simula el circuito con amplificadores ideales.

Respuesta del libro: el circuito de la figura 6.40c) (un integrador sumador que da vo', un integrador que da −vo y
un inversor).
"""

import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A, B = np.linalg.solve([[-15.0, -8.0], [8.0, -15.0]], [10.0, 0.0])  # particular A sen 4t + B cos 4t
    c1 = -4.0 - B  # vo(0) = c1 + B = −4
    c2 = 1.0 + c1 - 4 * A  # vo'(0) = −c1 + c2 + 4A = 1

    def vo(t):
        return (c1 + c2 * t) * math.exp(-t) + A * math.sin(4 * t) + B * math.cos(4 * t)

    return {f'vo({t:g} s) [V]': vo(t) for t in (0.5, 1.0, 2.0, 5.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
