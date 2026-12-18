"""Ejemplo 14.15 (Alexander y Sadiku, 3.ª ed., sección 14.10, pp. 652–653): respuesta en frecuencia de un pasabajas RC.

Figura 14.50: 8 kΩ en serie y, a la salida, 1 µF en paralelo con 1 kΩ. Con Z = 1 kΩ ∥ (1/jωC),
H = Z/(8 kΩ + Z) = 1000/(9000 + jω·8) = 1/(9 + j16π × 10⁻³ f), con f en Hz: H(0) = 1/9 y el corte es donde la
parte imaginaria iguala a la real, f = 9/(16π × 10⁻³).

Respuesta del libro (corregida, véase la errata en los apuntes): H = 1/(9 + j16π × 10⁻³ f), un pasabajas; de
ahí H(0) = 0.1111 y fc = 179.05 Hz.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R1, R2, C = 8e3, 1e3, 1e-6
    # H = R2/(R1 + R2 + jωR1R2C) = 1/(a + jbf), dividiendo por R2 y con ω = 2πf
    a = (R1 + R2) / R2
    b = 2 * math.pi * R1 * C
    return {'H(0)': 1 / a, 'fc [Hz]': a / b}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
