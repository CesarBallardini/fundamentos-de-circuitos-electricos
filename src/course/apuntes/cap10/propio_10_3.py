"""Ejemplo propio 10.3: aportes de dos fuentes y una armónica en la red de tres barras (datos supuestos).

La red del ejemplo propio 10.1. a) Aportes del generador y de la red externa a la corriente de la línea 1-2 (cada
fuente sola, la otra con su fuerza electromotriz en corto). b) La corriente con la red externa girada −3°. c) Una
corriente de quinta armónica de 25 A de pico inyectada en la barra 2: a 250 Hz las reactancias inductivas se
multiplican por 5 y la susceptancia del banco también; las fuerzas electromotrices están en corto. Se buscan además
el pico de la impedancia vista desde la barra 2 en función del orden h y su estimación sqrt(1/(X_red·B)), con la
reactancia de la red sola (sin carga ni banco) a 50 Hz.

Resultado de los apuntes: I12' = 938.92∠−73.587° A, I12'' = 860.79∠89.915° A, I12 con −3° = 314.33∠−7.52° A,
Z22(5ω) = 121.225∠76.20° Ω, V2(5) = 3030.6∠76.20° V (sin banco, 75.99∠81.40° Ω y 1900 V), pico en h = 8.28
con 1166.1 Ω, X_red = 18.66 Ω, h ≈ 7.32.
"""

import cmath
import math
import sys

import numpy as np
from scipy.optimize import minimize_scalar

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


def z22(h, banco=True, carga=True):
    """Impedancia vista desde la barra 2 (elemento 2,2 de Zbus) en el orden armónico h."""
    Y = ybus(h, banco)
    if not carga:
        Y[1, 1] -= 1 / (ZC.real + 1j * ZC.imag * h)
    return complex(np.linalg.inv(Y)[1, 1])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Y, inyeccion = ybus(), inyecciones()
    Vg = np.linalg.solve(Y, [inyeccion[0], 0, 0])  # el generador solo
    Vr = np.linalg.solve(Y, [0, 0, inyeccion[2]])  # la red externa sola
    I12g = complex((Vg[0] - Vg[1]) / Z12)
    I12r = complex((Vr[0] - Vr[1]) / Z12)
    pico = minimize_scalar(lambda h: -abs(z22(h)), bounds=(7, 10), method='bounded', options={'xatol': 1e-10})
    X_red = z22(1, banco=False, carga=False).imag
    return {
        'I12 con el generador solo [A]': I12g,
        'I12 con la red externa sola [A]': I12r,
        'I12 [A]': I12g + I12r,
        'I12 con la red externa a −3° [A]': I12g + I12r * cmath.rect(1, math.radians(-3)),
        'Z22 a 250 Hz [Ω]': z22(5),
        'V2 a 250 Hz [V]': 25 * z22(5),
        'Z22 a 250 Hz sin el banco [Ω]': z22(5, banco=False),
        'V2 a 250 Hz sin el banco [V]': 25 * z22(5, banco=False),
        'h de la resonancia': pico.x,
        '|Z22| en la resonancia [Ω]': abs(z22(pico.x)),
        'X_red [Ω]': X_red,
        'h estimado': math.sqrt(1 / (X_red * BB)),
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
