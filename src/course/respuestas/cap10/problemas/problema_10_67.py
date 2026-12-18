"""Problema 10.67 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin de un puente.

Figura 10.110: puente alimentado por una fuente de 60∠45° V entre T y tierra: de T al terminal a, 13 − j5 Ω; de T al
terminal b, 12 Ω; de a a tierra, 10 Ω; de b a tierra, 8 + j6 Ω.

Vth = Va − Vb con dos divisores de tensión; Zth = (13 − j5) ∥ 10 + 12 ∥ (8 + j6), con la fuente en corto;
IN = Vth/Zth.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(60, math.radians(45))
    Vth = Vs * 10 / (13 - 5j + 10) - Vs * (8 + 6j) / (12 + 8 + 6j)
    Zth = par(13 - 5j, 10) + par(12, 8 + 6j)
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
        'IN [A]': Vth / Zth,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
