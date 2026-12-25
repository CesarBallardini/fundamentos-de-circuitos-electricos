"""Ejemplo propio 14.2: la resonancia del banco de capacitores con la red (datos supuestos).

La red de tres barras del capítulo 10 (132 kV, 50 Hz, valores de pico por fase) con el banco de 1 mS de la barra 2.
Modelo de armónicas: las reactancias inductivas por h, la del banco por 1/h, las resistencias sin cambio; las fuentes
de tensión apagadas (los generadores quedan como sus reactancias). a) Estimación h = √(Scc/QC), con la reactancia
de Thevenin de la red sola vista desde la barra 2 a 50 Hz, Scc = 132²/Xred y QC = 132²·B (MVA y Mvar con la tensión
de línea en kV). b) Barrido de |Z22(h)|, sin la carga y con ella: el pico y, con la carga, el orden donde la fase de
Z22 se anula. c) Amplificación de la corriente en el banco: |V2|/(XC/h) en el pico, por ampere inyectado.

Resultado de los apuntes: Zred = 3.7406 + j18.6619 Ω, Scc = 933.67 MVA, QC = 17.424 Mvar, h estimado 7.320; pico
sin la carga 4988 Ω en h = 7.321; con la carga 1166.08 Ω en h = 8.2815 (414.08 Hz), fase nula en h = 8.240;
amplificación 9.66; en h = 5, 121.23 Ω con el banco y 75.99 Ω sin él.
"""

import math
import sys

import numpy as np
from scipy.optimize import brentq, minimize_scalar

# Datos supuestos de la red de tres barras del capítulo 10 (por fase, valores de pico, reactancias a 50 Hz).
Z12, Z13, Z23 = 9.6 + 32j, 14.4 + 48j, 6 + 20j  # líneas de 80, 120 y 50 km, 0.12 + j0.40 Ω/km
XG, XR = 25.0, 8.0  # generador de la barra 1 y red externa de la barra 3
ZC = 200 + 60j  # carga de la barra 2
BB = 1e-3  # banco de capacitores de la barra 2: j1 mS


def ybus(h, banco=False, carga=True, zf=None):
    """Ybus en el orden armónico h, con las fuentes apagadas: reactancias inductivas por h, la del banco por 1/h.

    zf, si se da, es la impedancia de una rama más entre la barra 2 y tierra (el filtro).
    """

    def z(zz):
        return zz.real + 1j * zz.imag * h

    y12, y13, y23 = 1 / z(Z12), 1 / z(Z13), 1 / z(Z23)
    # fmt: off
    y = np.array([[y12 + y13 + 1 / (1j * XG * h), -y12,        -y13],
                  [-y12,                          y12 + y23,   -y23],
                  [-y13,                          -y23,        y13 + y23 + 1 / (1j * XR * h)]])
    # fmt: on
    if carga:
        y[1, 1] += 1 / z(ZC)
    if banco:
        y[1, 1] += 1j * BB * h
    if zf is not None:
        y[1, 1] += 1 / zf
    return y


def z22(h, **opciones):
    """Impedancia vista desde la barra 2 en el orden armónico h (elemento 2,2 de Zbus = Ybus⁻¹)."""
    return complex(np.linalg.inv(ybus(h, **opciones))[1, 1])


def pico(funcion, a, b, signo=1.0):
    """Orden armónico y valor del máximo (signo 1) o del mínimo (signo −1) de |funcion| entre a y b."""
    r = minimize_scalar(lambda h: -signo * abs(funcion(h)), bounds=(a, b), method='bounded', options={'xatol': 1e-10})
    return float(r.x), abs(funcion(r.x))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    z_red = z22(1, carga=False)
    scc = 132**2 / z_red.imag
    qc = 132**2 * BB
    h_vacia, z_vacia = pico(lambda h: z22(h, banco=True, carga=False), 6, 9)
    h_carga, z_carga = pico(lambda h: z22(h, banco=True), 6, 11)
    return {
        'Zred en 50 Hz [Ω]': z_red,
        'Scc [MVA]': scc,
        'QC [Mvar]': qc,
        'h estimado': math.sqrt(scc / qc),
        'h del pico sin la carga': h_vacia,
        '|Z22| en el pico sin la carga [Ω]': z_vacia,
        'h del pico con la carga': h_carga,
        '|Z22| en el pico con la carga [Ω]': z_carga,
        'h de la fase nula con la carga': brentq(lambda h: z22(h, banco=True).imag, 7.5, 9),
        'Ibanco/Iinyectada': z_carga / ((1 / BB) / h_carga),
        '|Z22| en h = 5 con el banco [Ω]': abs(z22(5, banco=True)),
        '|Z22| en h = 5 sin el banco [Ω]': abs(z22(5)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()
