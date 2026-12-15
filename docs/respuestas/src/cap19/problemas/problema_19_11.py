"""Problema 19.11 (Alexander y Sadiku, 3.ª ed., sección 19.2): equivalente en T de una red recíproca.

[z] = [6 + j3, 5 − j2; 5 − j2, 8 − j] Ω es recíproca, así que tiene un equivalente en T: rama común Z3 = z12, rama de
entrada Z1 = z11 − z12 y rama de salida Z2 = z22 − z12. A ω = 1 rad/s, un jX es una inductancia de X H y un −jX, un
capacitor de 1/X F.
"""

import sys

import numpy as np


def limpio(x, mayor=0.0):
    """X sin el redondeo: 0 si |x| ≤ 1e-10·mayor, y sin la parte real o imaginaria menor que 1e-11·|x|."""
    x = 0j if abs(x) <= 1e-10 * mayor else complex(x)
    re = 0.0 if abs(x.real) <= 1e-11 * abs(x) else x.real
    im = 0.0 if abs(x.imag) <= 1e-11 * abs(x) else x.imag
    return complex(re + 0.0, im + 0.0) if im else re + 0.0  # float si es real; + 0.0 quita el signo de −0


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = np.array([[6 + 3j, 5 - 2j], [5 - 2j, 8 - 1j]])
    return {
        'Z1 (serie, entrada) [Ω]': limpio(z[0, 0] - z[0, 1]),
        'Z3 (rama común) [Ω]': limpio(z[0, 1]),
        'Z2 (serie, salida) [Ω]': limpio(z[1, 1] - z[0, 1]),
        'a ω = 1 rad/s': '1 Ω + 5 H; 5 Ω + 0.5 F; 3 Ω + 1 H',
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
