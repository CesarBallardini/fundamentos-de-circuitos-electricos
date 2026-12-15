"""Problema 18.53 (Alexander y Sadiku, 3.ª ed., sección 18.5): integral de |F|² por Parseval.

Señal f = e^(−2|t|); J = ∫ |F(ω)|² dω.

Planteo: Parseval: J = 2π ∫ f² dt = 2π·2 ∫ e^(−4t) dt de 0 a ∞ = π (F = 4/(4 + ω²)).

El programa integra |F|² = 16/(4 + ω²)² con quad, directamente en la frecuencia.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    J = quad(lambda w: 16 / (4 + w**2) ** 2, -np.inf, np.inf, epsabs=1e-12, epsrel=1e-10)[0]  # F = 4/(4 + ω²)
    return {'J': J}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
