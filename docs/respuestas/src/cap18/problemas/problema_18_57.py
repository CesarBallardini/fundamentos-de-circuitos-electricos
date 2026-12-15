"""Problema 18.57 (Alexander y Sadiku, 3.ª ed., sección 18.5): energía de una exponencial anticausal.

Corriente i = 2e^(t)u(−t) A; energía en 1 Ω y porcentaje en |ω| < 5 rad/s.

Planteo: W = ∫ 4e^(2t) dt de −∞ a 0 = 2; |I|² = 4/(1 + ω²), (1/π) ∫ 4/(1 + ω²) dω de 0 a 5 = (4/π) arctan 5, que es
el (2/π) arctan 5 de W.

El programa integra con quad: i² en el tiempo y |I|² en la frecuencia.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = quad(lambda t: (2 * np.exp(t)) ** 2, -np.inf, 0, epsabs=1e-12, epsrel=1e-10)[0]
    W_banda = quad(lambda w: 4 / (1 + w**2), 0, 5, epsabs=1e-12, epsrel=1e-10)[0] / np.pi  # |I|² = 4/(1 + ω²)
    return {'W [J]': W, 'porcentaje en |ω| < 5 [%]': 100 * W_banda / W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
