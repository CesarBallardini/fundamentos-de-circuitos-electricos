"""Problema 18.56 (Alexander y Sadiku, 3.ª ed., sección 18.5): energía total y en una banda.

Tensión v = t e^(−2t)u(t) V sobre 1 Ω; energía total y fracción en |ω| ≤ 2 rad/s.

Planteo: W = ∫ t²e^(−4t) dt = 2/4³; |V|² = 1/(4 + ω²)², y (1/π) ∫ dω/(4 + ω²)² de 0 a 2 = (1/16π)(π/4 + ½), así que
la fracción es ½ + 1/π.

El programa integra con quad: v² en el tiempo y |V|² en la frecuencia.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = quad(lambda t: (t * np.exp(-2 * t)) ** 2, 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    W_banda = quad(lambda w: 1 / (4 + w**2) ** 2, 0, 2, epsabs=1e-12, epsrel=1e-10)[0] / np.pi  # |V|² = 1/(4 + ω²)²
    return {'W [J]': W, 'fracción en |ω| ≤ 2': W_banda / W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
