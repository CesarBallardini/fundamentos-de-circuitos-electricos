"""Problema 18.52 (Alexander y Sadiku, 3.ª ed., sección 18.5): integral de f² por Parseval.

F(ω) = 1/(3 + jω); J = ∫ f² dt.

Planteo: Parseval: J = (1/2π) ∫ dω/(9 + ω²) = (1/2π)(π/3) = 1/6 (o f = e^(−3t)u(t), ∫ e^(−6t) dt).

El programa integra |F|² con quad, en la frecuencia.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    J = quad(lambda w: 1 / (9 + w**2), -np.inf, np.inf, epsabs=1e-12, epsrel=1e-10)[0] / (
        2 * np.pi
    )  # |F|² = 1/(9 + ω²)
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
