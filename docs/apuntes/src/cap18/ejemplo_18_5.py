"""Ejemplo 18.5 (Alexander y Sadiku, 3.ª ed., sección 18.3, pp. 827–828): un triángulo, por la segunda derivada.

Figura 18.14: el triángulo f = 1 − |t| entre −1 y 1. Su segunda derivada son tres impulsos,
δ(t + 1) − 2δ(t) + δ(t − 1) (figura 18.15), así que (jω)²F = e^(jω) − 2 + e^(−jω) = 2 cos ω − 2 y
F(ω) = 2(1 − cos ω)/ω².
El programa lo comprueba integrando la definición con quad (la señal es par: F = 2 ∫ (1 − t) cos ωt dt entre 0 y
1): F(0) es el área del triángulo, 1, y F(1) = 2(1 − cos 1).

Respuesta del libro: F(ω) = 2(1 − cos ω)/ω².
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""

    def transformada(w):
        """La transformada por la definición; el triángulo es par."""
        return 2 * quad(lambda t: (1 - t) * np.cos(w * t), 0, 1, epsabs=1e-12, epsrel=1e-10)[0]

    return {'F(ω)': '2(1 − cos ω)/ω²', 'F(0)': transformada(0.0), 'F(1)': transformada(1.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
