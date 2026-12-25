"""Problema de práctica 13.13 (Alexander y Sadiku, 3.ª ed., sección 13.8, p. 589): io con dos bobinas acopladas.

Figura 13.55: fuente de 8 cos(4t + 50°) V; 20 Ω, la bobina de 5 H (punto arriba) y 10 Ω en la malla A; la bobina
de 4 H (punto abajo), 12 Ω, la bobina de 6 H y el capacitor de 25 mF en la malla B; 10 Ω, el capacitor y 8 Ω en la
malla C, de abajo; k = 0.4, M = k √(5·4). Con ω = 4 rad/s y las tres corrientes de malla horarias, IA baja por la
bobina de 5 H y entra por su punto, IB sube por la de 4 H y entra por el suyo: la mutua lleva signo más; io = IC.
Comprobación: el balance de potencia promedio (fasores de amplitud, factor ½).

Respuesta del libro: io = 0.1006 cos(4t + 68.52°) A.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 4.0  # rad/s
    Vs = cmath.rect(8, math.radians(50))
    M = 0.4 * math.sqrt(5 * 4)  # H
    ZM = 1j * w * M
    ZC = 1 / (1j * w * 25e-3)
    # fmt: off
    Z = np.array([[20 + 1j * w * 5 + 10, ZM,                                  -10],
                  [ZM,                   1j * w * 4 + 12 + 1j * w * 6 + ZC,   -ZC],
                  [-10,                  -ZC,                                 10 + ZC + 8]])
    # fmt: on
    IA, IB, IC = (complex(x) for x in np.linalg.solve(Z, np.array([Vs, 0, 0])))
    corrientes = {20: IA, 10: IA - IC, 12: IB, 8: IC}
    return {
        'M [H]': M,
        'IA [A]': IA,
        'IB [A]': IB,
        'Io [A]': IC,
        '|io| [A]': abs(IC),
        '∠io [°]': math.degrees(cmath.phase(IC)),
        'P fuente [W]': 0.5 * (Vs * IA.conjugate()).real,
        'P resistores [W]': 0.5 * sum(r * abs(i) ** 2 for r, i in corrientes.items()),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
