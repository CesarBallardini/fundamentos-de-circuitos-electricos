"""Problema 19.60 (Alexander y Sadiku, 3.ª ed., sección 19.6): una T que realiza una matriz z a 10⁶ rad/s.

[z] = [4 + j3, 2; 2, 5 − j] kΩ a ω = 10⁶ rad/s es recíproca, así que tiene un equivalente en T: Z1 = z11 − z12 = 2 + j3
kΩ, Z3 = z12 = 2 kΩ y Z2 = z22 − z12 = 3 − j1 kΩ. Una reactancia positiva X es una inductancia X/ω y una negativa, un
capacitor 1/(ω·|X|).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 1e6
    z = np.array([[4 + 3j, 2], [2, 5 - 1j]]) * 1e3
    Z1, Z3, Z2 = z[0, 0] - z[0, 1], z[0, 1], z[1, 1] - z[0, 1]
    return {
        'rama de entrada': f'{Z1.real / 1e3:.4g} kΩ en serie con {Z1.imag / w * 1e3:.4g} mH',
        'rama común': f'{Z3.real / 1e3:.4g} kΩ',
        'rama de salida': f'{Z2.real / 1e3:.4g} kΩ en serie con {-1 / (w * Z2.imag) * 1e9:.4g} nF',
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
