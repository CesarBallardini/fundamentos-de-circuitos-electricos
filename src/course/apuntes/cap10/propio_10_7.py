"""Ejemplo propio 10.7: el equivalente de Thevenin de una barra y su nivel de cortocircuito (datos supuestos).

La red del ejemplo propio 10.1, vista desde la barra 2. a) Vth es la tensión de operación de la barra y Zth el
elemento (2, 2) de Zbus = Ybus⁻¹. b) Corriente de un cortocircuito franco, Vth/Zth, y potencia de cortocircuito
√3·132 kV·I eficaz. c) Tensión de la barra con una carga nueva de 400 + j120 Ω (divisor con Zth). d) Lo mismo de b)
sin la línea 1-3 y sin la línea 2-3.

Resultado de los apuntes: Zth = 5.1157 + j17.8007 Ω, Icc = 1309.23 − j5586.58 A (4057.3 A eficaces), Scc = 927.6
MVA, V2' = 103.716∠−4.931 kV; sin la línea 1-3, 18.64∠74.01° Ω, 4035.3 A y 922.6 MVA; sin la 2-3, 46.45∠65.77° Ω,
101.93∠−7.65° kV, 1551.7 A y 354.8 MVA.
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


def thevenin(sin_linea=None):
    """Vth (la tensión de operación) y Zth (elemento 2,2 de Zbus) de la barra 2."""
    Y = ybus(sin_linea=sin_linea)
    V = np.linalg.solve(Y, inyecciones())
    return complex(V[1]), complex(np.linalg.inv(Y)[1, 1])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vth, Zth = thevenin()
    Icc = Vth / Zth
    Zn = 400 + 120j
    V2n = Vth * Zn / (Zn + Zth)
    r = {
        'Zth [Ω]': Zth,
        'Vth [kV]': Vth / 1e3,
        'Icc [A]': Icc,
        'Icc eficaz [A]': abs(Icc) / math.sqrt(2),
        'Scc [MVA]': math.sqrt(3) * 132e3 * abs(Icc) / math.sqrt(2) / 1e6,
        'V2 con la carga nueva [kV]': V2n / 1e3,
        'I de la carga nueva [A]': V2n / Zn,
    }
    for linea in ('1-3', '2-3'):
        Vth, Zth = thevenin(linea)
        Icc = Vth / Zth
        r[f'Zth sin la línea {linea} [Ω]'] = Zth
        r[f'Vth sin la línea {linea} [kV]'] = Vth / 1e3
        r[f'Icc sin la línea {linea} [A]'] = Icc
        r[f'Icc eficaz sin la línea {linea} [A]'] = abs(Icc) / math.sqrt(2)
        r[f'Scc sin la línea {linea} [MVA]'] = math.sqrt(3) * 132e3 * abs(Icc) / math.sqrt(2) / 1e6
    return r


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
