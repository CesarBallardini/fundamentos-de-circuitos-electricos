"""Problema 19.16 (Alexander y Sadiku, 3.ª ed., sección 19.2): tensión de salida de una red z cargada con una bobina.

Figura 19.77: fuente de 15 cos 2t V con 5 Ω; z11 = 10 Ω, z12 = z21 = j6 Ω, z22 = 4 Ω a ω = 2 rad/s; carga de 2 H, jωL =
j4 Ω. Con las fórmulas de 19.14, ZTh = 4 − (j6)²/15 = 6.4 Ω y VTh = j6·15/15 = j6 V; vo resulta del divisor entre ZTh y
j4 Ω. Fasores de pico, porque la fuente se da como función del tiempo.
"""

import cmath
import math
import sys


def limpio(x, mayor=0.0):
    """X sin el redondeo: 0 si |x| ≤ 1e-10·mayor, y sin la parte real o imaginaria menor que 1e-11·|x|."""
    x = 0j if abs(x) <= 1e-10 * mayor else complex(x)
    re = 0.0 if abs(x.real) <= 1e-11 * abs(x) else x.real
    im = 0.0 if abs(x.imag) <= 1e-11 * abs(x) else x.imag
    return complex(re + 0.0, im + 0.0) if im else re + 0.0  # float si es real; + 0.0 quita el signo de −0


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z11, z12, z21, z22 = 10, 6j, 6j, 4
    Vs, Zs, ZL = 15, 5, 2j * 2  # ZL = jωL con ω = 2 rad/s
    ZTh = z22 - z12 * z21 / (z11 + Zs)
    VTh = z21 * Vs / (z11 + Zs)
    Vo = VTh * ZL / (ZTh + ZL)
    fase = math.degrees(cmath.phase(Vo))
    vo = rf'${abs(Vo):.4g}\cos(2t {"-" if fase < 0 else "+"} {abs(fase):.4g}^\circ)$'
    return {
        'VTh [V]': limpio(VTh),
        'ZTh [Ω]': limpio(ZTh),
        'Vo [V]': limpio(Vo),
        'vo(t) [V]': vo,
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
