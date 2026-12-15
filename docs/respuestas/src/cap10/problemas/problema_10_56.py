"""Problema 10.56 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalentes de Thevenin y de Norton de otras dos redes.

Figura 10.99: a) Fuente de 2∠0° A que entra en a, en paralelo con 6 Ω en serie con j4 Ω ∥ (−j2) Ω.
b) Fuente de 120∠45° V, 30 Ω en serie, 60 Ω en derivación, j10 Ω hasta a y −j5 Ω de a a tierra.

a) Zth = 6 + j4 ∥ (−j2) = 6 − j4 Ω y Vth = 2·Zth. b) El Thevenin de la fuente con 30 Ω y 60 Ω es
120∠45°·60/90 con 30 ∥ 60 = 20 Ω; luego Vth = V'·(−j5)/(20 + j10 − j5) y Zth = (−j5) ∥ (j10 + 20).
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
    Zth_a = 6 + par(4j, -2j)
    Vth_a = 2 * Zth_a
    V_izq = cmath.rect(120, math.radians(45)) * 60 / (30 + 60)  # Thevenin de la fuente con 30 y 60 Ω
    Z_izq = par(30, 60)
    Vth_b = V_izq * (-5j) / (Z_izq + 10j - 5j)
    Zth_b = par(-5j, 10j + Z_izq)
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
