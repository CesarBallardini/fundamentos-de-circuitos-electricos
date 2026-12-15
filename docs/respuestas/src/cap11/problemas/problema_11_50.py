"""Problema 11.50 (Alexander y Sadiku, 3.ª ed., sección 11.6): impedancia de tres cargas a partir de sus potencias.

a) P = 1 kW con fp 0.8 adelantado a 220 V rms; b) P = 1.5 kW y Q = 2 kVAR inductiva con 12 A rms;
c) S = 4500∠60° VA con V = 120∠45° V (eficaz, como en toda la sección). Z = Vrms²/S* si se conoce la tensión;
Z = S/Irms² si se conoce la corriente.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Sa = complex(1000, -1000 * math.tan(math.acos(0.8)))  # adelantado: Q < 0
    Sb = complex(1500, 2000)
    Sc = cmath.rect(4500, math.radians(60))
    return {
        'a) Z [Ω]': 220**2 / Sa.conjugate(),
        'b) Z [Ω]': Sb / 12**2,
        'c) Z [Ω]': 120**2 / Sc.conjugate(),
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
