"""Problema 11.1 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia instantánea y promedio.

v = 160 cos 50t V e i = −20 sen(50t − 30°) A. Como −sen x = cos(x + 90°), i = 20 cos(50t + 60°) A; con
p = vi = ½VmIm[cos(θv − θi) + cos(2ωt + θv + θi)], el término constante es P.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vm, Im = 160.0, 20.0  # V, A (pico)
    theta_v, theta_i = 0.0, -30.0 + 90.0  # −20 sen(50t − 30°) = 20 cos(50t + 60°)
    omega = 50.0  # rad/s
    P = 0.5 * Vm * Im * math.cos(math.radians(theta_v - theta_i))
    p_t = f'${P:.4g} + {0.5 * Vm * Im:.4g}\\cos({2 * omega:.4g}t + {theta_v + theta_i:.4g}^\\circ)$'
    return {'p(t) [W]': p_t, 'P [W]': P}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
