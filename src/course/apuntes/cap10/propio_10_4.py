"""Ejemplo propio 10.4: el generador de la red de tres barras como fuente de corriente (datos supuestos).

El generador de la barra 1, EG = 112∠6° kV detrás de j25 Ω, en la forma de Norton: IN = EG/(j25) en paralelo con
j25 Ω. Con la tensión de la barra 1 de la red del ejemplo propio 10.1, las dos formas entregan la misma corriente IG;
por la reactancia circulan corrientes distintas, y la potencia reactiva que absorbe (trifásica, 3·½·X·|I|²) también.

Resultado de los apuntes: IN = 4480∠−84° A, IG = 357.79∠−9.06° A en las dos formas, 4400.6 A por la reactancia en
la forma de Norton, 4.8 y 726.2 Mvar, 58.04 + j10.82 MVA en los bornes.
"""

import cmath
import math
import sys

import numpy as np

# Datos supuestos de la red (por fase, valores de pico, 50 Hz).
Z12, Z13, Z23 = 9.6 + 32j, 14.4 + 48j, 6 + 20j  # líneas de 80, 120 y 50 km, 0.12 + j0.40 Ω/km
EG = cmath.rect(112e3, math.radians(6))  # generador de la barra 1, detrás de j25 Ω
ER = cmath.rect(108e3, 0.0)  # red externa de la barra 3, detrás de j8 Ω
XG, XR = 25.0, 8.0
ZC = 200 + 60j  # carga de la barra 2
BB = 1e-3  # banco de capacitores de la barra 2: j1 mS


def ybus(h=1, banco=True, sin_linea=None):
    """Matriz de admitancias de barra en el orden armónico h (reactancias inductivas por h, la del banco por 1/h)."""

    def z(zz):
        return zz.real + 1j * zz.imag * h

    y = {'1-2': 1 / z(Z12), '1-3': 1 / z(Z13), '2-3': 1 / z(Z23)}
    if sin_linea:
        y[sin_linea] = 0
    yg, yr, yc = 1 / (1j * XG * h), 1 / (1j * XR * h), 1 / z(ZC)
    yb = 1j * BB * h if banco else 0
    # fmt: off
    return np.array([[y['1-2'] + y['1-3'] + yg,  -y['1-2'],                        -y['1-3']],
                     [-y['1-2'],                 y['1-2'] + y['2-3'] + yc + yb,   -y['2-3']],
                     [-y['1-3'],                 -y['2-3'],                        y['1-3'] + y['2-3'] + yr]])
    # fmt: on


def inyecciones():
    """Las fuentes en forma de Norton: EG/(jXG) en la barra 1 y ER/(jXR) en la barra 3."""
    return np.array([EG / (1j * XG), 0, ER / (1j * XR)])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, V2, V3 = np.linalg.solve(ybus(), inyecciones())
    IN = EG / (1j * XG)
    IG_thevenin = (EG - V1) / (1j * XG)
    IX = V1 / (1j * XG)  # la corriente que se desvía por la reactancia en la forma de Norton
    return {
        'V1 [kV]': complex(V1 / 1e3),
        'V2 [kV]': complex(V2 / 1e3),
        'V3 [kV]': complex(V3 / 1e3),
        'IN [A]': IN,
        'IG en la forma de Thevenin [A]': complex(IG_thevenin),
        'IG en la forma de Norton [A]': complex(IN - IX),
        'I por la reactancia en la forma de Norton [A]': complex(IX),
        'Q de la reactancia en la forma serie [Mvar]': 3 * 0.5 * XG * abs(IG_thevenin) ** 2 / 1e6,
        'Q de la reactancia en la forma paralelo [Mvar]': 3 * 0.5 * XG * abs(IX) ** 2 / 1e6,
        'S en los bornes [MVA]': complex(3 * 0.5 * V1 * np.conj(IG_thevenin) / 1e6),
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
