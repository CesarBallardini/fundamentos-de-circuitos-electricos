"""Problema 10.55 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin y de Norton de dos redes.

Figura 10.98: a) Fuente de 50∠30° V, j20 Ω en serie, −j10 Ω en derivación y 10 Ω hasta el terminal a.
b) Fuente de 4∠0° A en paralelo con 8 Ω, −j5 Ω hasta a y j10 Ω de a a tierra.

a) Vth = 50∠30°·(−j10)/(j20 − j10) y Zth = 10 + j20 ∥ (−j10). b) La fuente de 4 A con 8 Ω es una de 32 V con
8 Ω en serie: Vth = 32·j10/(8 − j5 + j10) y Zth = (8 − j5) ∥ j10. En los dos, IN = Vth/Zth.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(50, math.radians(30))
    Vth_a = Vs * (-10j) / (20j - 10j)
    Zth_a = 10 + par(20j, -10j)
    Vth_b = 4 * 8 * 10j / (8 - 5j + 10j)
    Zth_b = par(8 - 5j, 10j)
    return {
        'a) Zth [Ω]': Zth_a,
        'a) Vth [V]': Vth_a,
        'a) IN [A]': Vth_a / Zth_a,
        'b) Zth [Ω]': Zth_b,
        'b) Vth [V]': Vth_b,
        'b) IN [A]': Vth_b / Zth_b,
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
