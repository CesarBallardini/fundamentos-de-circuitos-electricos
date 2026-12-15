"""Problema 18.54 (Alexander y Sadiku, 3.ª ed., sección 18.5): energía de una exponencial.

Señal f = 4e^(−t)u(t); energía total (en 1 Ω).

Planteo: W = ∫ 16e^(−2t) dt = 8 = (1/π) ∫ 16/(1 + ω²) dω de 0 a ∞.

El programa integra f² en el tiempo con quad.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = quad(lambda t: (4 * np.exp(-t)) ** 2, 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    return {'W [J]': W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
