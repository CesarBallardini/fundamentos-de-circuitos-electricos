"""Ejemplo propio 10.1: la red de tres barras como Ybus·V = I (datos supuestos).

Red de 132 kV y 50 Hz por fase, con fasores de pico: líneas 1-2, 1-3 y 2-3 de 9.6 + j32, 14.4 + j48 y 6 + j20 Ω;
generador de 112∠6° kV detrás de j25 Ω en la barra 1; red externa de 108∠0° kV detrás de j8 Ω en la barra 3; carga
de 200 + j60 Ω y banco de capacitores de j1 mS en la barra 2.

Planteo: cada fuente con su reactancia pasa a la forma de Norton (corriente inyectada y admitancia a tierra), Ybus
se forma por inspección y Ybus·V = I da las tensiones de barra; las corrientes de línea salen de la ley de Ohm y la
LCK de la barra 2 se comprueba.

Resultado de los apuntes: V1 = 110.02∠1.50° kV, V2 = 106.27∠−2.84° kV, V3 = 107.94∠−0.56° kV,
I12 = 269.54∠−8.51° A, I13 = 88.30∠−10.75° A, I23 = 219.67∠173.66° A.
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
    Y = ybus()
    V1, V2, V3 = np.linalg.solve(Y, inyecciones())
    I12, I13, I23 = (V1 - V2) / Z12, (V1 - V3) / Z13, (V2 - V3) / Z23
    IC, IB = V2 / ZC, 1j * BB * V2
    return {
        'Y11 [mS]': complex(Y[0, 0] * 1e3),
        'Y12 [mS]': complex(Y[0, 1] * 1e3),
        'Y22 [mS]': complex(Y[1, 1] * 1e3),
        'Y33 [mS]': complex(Y[2, 2] * 1e3),
        'V1 [kV]': complex(V1 / 1e3),
        'V2 [kV]': complex(V2 / 1e3),
        'V3 [kV]': complex(V3 / 1e3),
        'I12 [A]': complex(I12),
        'I13 [A]': complex(I13),
        'I23 [A]': complex(I23),
        'IG [A]': complex((EG - V1) / (1j * XG)),
        'IR [A]': complex((ER - V3) / (1j * XR)),
        'IC [A]': complex(IC),
        'IB [A]': complex(IB),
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
