"""Problema 14.49 (Alexander y Sadiku, 3.ª ed., sección 14.7): pasabajas de primer orden evaluado en ω = 2.

H(ω) = 4/(2 + j10ω) = 2/(1 + j5ω): un pasabajas con ωc = 1/5 rad/s. En ω = 2 rad/s, HdB = 20·log10|H| y la
fase es el ángulo de H.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    h = 4 / (2 + 10j * 2)  # en ω = 2 rad/s
    return {
        'ωc [rad/s]': 2 / 10,
        'HdB en ω = 2 [dB]': 20 * math.log10(abs(h)),
        'fase en ω = 2 [°]': math.degrees(cmath.phase(h)),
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
