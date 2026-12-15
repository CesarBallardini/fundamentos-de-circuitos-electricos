"""Problema 17.74 (Alexander y Sadiku, 3.ª ed., sección 17.8): corriente con armónicas de 100π y 200π rad/s.

An∠φn = an − j·bn: 8 − j6 en 100π rad/s y −4 + j3 en 200π rad/s. Sobre 2 Ω, P = R·Irms² con
Irms² = 16 + (∣I1∣² + ∣I2∣²)/2. La primera respuesta es una expresión: el programa la escribe como texto.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i1 = 8 - 6j  # an − j·bn de 100π rad/s
    i2 = -4 + 3j  # an − j·bn de 200π rad/s
    return {
        'a) i(t) [A]': f'4 + {abs(i1):.4g} cos(100πt − {-math.degrees(cmath.phase(i1)):.2f}°) + {abs(i2):.4g} '
        f'cos(200πt + {math.degrees(cmath.phase(i2)):.2f}°)',
        'b) P [W]': 2 * (4**2 + (abs(i1) ** 2 + abs(i2) ** 2) / 2),
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
