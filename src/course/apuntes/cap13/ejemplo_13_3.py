"""Ejemplo 13.3 (Alexander y Sadiku, 3.ª ed., sección 13.3, p. 566): la energía de dos bobinas en un instante.

Figura 13.16: v = 60 cos(4t + 30°) V, 10 Ω y la bobina de 5 H (punto arriba) en el lazo 1; la de 4 H (punto
abajo) y 1/16 F en el lazo 2; M = 2.5 H. Las dos corrientes de lazo horarias entran por los puntos:
(10 + j20)I1 + j10I2 = 60∠30° y j10I1 + (j16 − j4)I2 = 0. En t = 1 s,
w = ½L1i1² + ½L2i2² + Mi1i2.

Respuesta del libro: k = 0.559, I1 = 3.905∠−19.4° A, I2 = 3.254∠160.6° A; en t = 1 s, i1 = −3.389 A,
i2 = 2.824 A y w = 20.73 J.
"""

import cmath
import math
import sys

import numpy as np


def texto(valor):
    """Cómo se imprime un valor: un complejo como a+bj, sin residuos de redondeo; una lista, separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(x) for x in valor)
    if isinstance(valor, complex):
        tope = 1e-9 * abs(valor)
        valor = complex(*(0.0 if abs(x) <= tope else x for x in (valor.real, valor.imag)))
    return f'{valor:.6g}'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    omega, L1, L2, M, C = 4.0, 5.0, 4.0, 2.5, 1 / 16
    # fmt: off
    Z = np.array([[10 + 1j * omega * L1, 1j * omega * M],
                  [1j * omega * M,       1j * omega * L2 + 1 / (1j * omega * C)]])
    # fmt: on
    I1, I2 = np.linalg.solve(Z, np.array([cmath.rect(60, math.radians(30)), 0]))
    t = 1.0
    i1 = (I1 * cmath.exp(1j * omega * t)).real  # i(t) = Re(I e^{jωt})
    i2 = (I2 * cmath.exp(1j * omega * t)).real
    return {
        'k': M / math.sqrt(L1 * L2),
        'I1 [A]': I1,
        'I2 [A]': I2,
        'i1(1 s) [A]': i1,
        'i2(1 s) [A]': i2,
        'w(1 s) [J]': 0.5 * L1 * i1**2 + 0.5 * L2 * i2**2 + M * i1 * i2,  # + : las dos entran por los puntos
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
