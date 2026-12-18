"""Problema 10.58 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalente de Thevenin de una fuente de corriente.

Figura 10.101: fuente de 5∠45° A que entra en el terminal a, con 8 − j6 Ω y j10 Ω en paralelo entre a y b (la
referencia).

Zth = (8 − j6) ∥ j10; Vth = 5∠45°·Zth.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Zth = par(8 - 6j, 10j)
    Vth = cmath.rect(5, math.radians(45)) * Zth
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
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
