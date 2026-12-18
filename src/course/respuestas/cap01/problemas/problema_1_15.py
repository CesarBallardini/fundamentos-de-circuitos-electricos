"""Problema 1.15 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): carga, potencia y energía con v = 5 di/dt.

Con i = A·e^−at (A = 3 A, a = 2 s⁻¹) y v = L·di/dt (L = 5 H): v = −L·a·A·e^−at = −30e^−2t V y
p = v·i = −L·a·A²·e^−2at = −90e^−4t W. La carga entre 0 y 2 s es q = (A/a)(1 − e^−2a) y la energía entre 0 y
3 s, W = −(L·a·A²/2a)(1 − e^−6a). La potencia y la energía absorbidas son negativas: el dispositivo entrega energía.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    A_i, a, L = 3.0, 2.0, 5.0  # A, 1/s, H
    coef_p = -L * a * A_i**2  # W: p = coef_p·e^(−2at)
    q = A_i / a * (1 - math.exp(-a * 2))  # C, ∫₀² A e^−at dt
    W = coef_p / (2 * a) * (1 - math.exp(-2 * a * 3))  # J, ∫₀³ p dt
    return {'a) q [C]': q, 'b) p(t) [W]': f'${coef_p:g}e^{{-{2 * a:g}t}}$', 'c) W [J]': W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
