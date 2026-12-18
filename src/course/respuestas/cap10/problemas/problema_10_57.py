"""Problema 10.57 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin y de Norton.

Figura 10.100: fuente de 60∠120° V con 5 − j10 Ω en serie hasta el nodo A; de A a tierra j20 Ω, y de A al
terminal a un resistor de 2 Ω.

Zth = 2 + (5 − j10) ∥ j20; Vth = 60∠120°·j20/(5 − j10 + j20); IN = Vth/Zth.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(60, math.radians(120))
    Zth = 2 + par(5 - 10j, 20j)
    Vth = Vs * 20j / (5 - 10j + 20j)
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
