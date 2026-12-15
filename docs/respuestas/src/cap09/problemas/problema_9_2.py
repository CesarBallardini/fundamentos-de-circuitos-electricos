"""Problema 9.2 (Alexander y Sadiku, 3.ª ed., sección 9.2): datos de una corriente senoidal.

is = 8 cos(500πt − 25°) A: la amplitud es 8 A, ω = 500π rad/s, f = ω/2π, y en t = 2 ms el argumento vale
π rad − 25° = 155°.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Im, omega, fase = 8.0, 500 * math.pi, -25.0  # is(t) = Im cos(ωt + φ)
    return {
        'a) Im [A]': Im,
        'b) ω [rad/s]': omega,
        'c) f [Hz]': omega / (2 * math.pi),
        'd) is(2 ms) [A]': Im * math.cos(omega * 2e-3 + math.radians(fase)),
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
