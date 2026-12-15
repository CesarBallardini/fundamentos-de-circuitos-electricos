"""Ejemplo 18.9 (Alexander y Sadiku, 3.ª ed., sección 18.5, pp. 833–834): energía en el tiempo y por Parseval.

La tensión v(t) = 5e^(−3t)u(t) V está aplicada a un resistor de 10 Ω. La energía disipada es
W = (1/R) ∫ v² dt; en la frecuencia, con V(ω) = 5/(3 + jω) y |V|² = 25/(9 + ω²), el teorema de Parseval da
W = (1/(Rπ)) ∫ |V|² dω de 0 a ∞. El programa calcula las dos integrales con quad: dan 25/60 = 0.4167 J.

Respuesta del libro: 41.67 J, una errata: multiplica por R en lugar de dividir (41.67 J sería la energía de una
corriente de 5e^(−3t)u(t) A en 10 Ω). Con la tensión dada, W = 0.4167 J.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    R = 10.0  # Ω
    W_t = quad(lambda t: (5 * np.exp(-3 * t)) ** 2 / R, 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    W_f = quad(lambda w: 25 / (9 + w**2), 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0] / (R * np.pi)
    return {'W en el tiempo [J]': W_t, 'W por Parseval [J]': W_f}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
