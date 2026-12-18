"""Problema 18.55 (Alexander y Sadiku, 3.ª ed., sección 18.5): transformada y energía de una exponencial.

Señal f = 5e^(−(t − 2))u(t) = 5e²·e^(−t)u(t); F(ω) y energía total (en 1 Ω).

Planteo: La señal es 5e² e^(−t)u(t), una exponencial que empieza en t = 0 (el escalón no está corrido); |F|² =
25e⁴/(1 + ω²) y W = (1/π) ∫ 25e⁴/(1 + ω²) dω de 0 a ∞ = 25e⁴/2. Nota: El escalón es u(t): la exponencial ya vale
5e² en el origen. Con u(t − 2) la energía sería 12.5 J.

F(ω) es una expresión y va como texto; la energía se integra con quad en la frecuencia.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    amplitud = 5 * np.e**2  # f = 5e² e^(−t)u(t), F = 5e²/(1 + jω)
    W = quad(lambda w: amplitud**2 / (1 + w**2), 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0] / np.pi
    return {'F(ω)': r'$\dfrac{5e^{2}}{1 + j\omega}$', 'W [J]': W}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
