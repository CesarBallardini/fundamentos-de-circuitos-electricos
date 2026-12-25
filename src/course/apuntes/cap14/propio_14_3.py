"""Ejemplo propio 14.3: un filtro de quinta armónica en lugar del banco (datos supuestos).

La red de tres barras del capítulo 10 con un filtro sintonizado (R, L y C en serie, de la barra 2 a tierra) en lugar
del banco de 1 mS: la misma reactancia a 50 Hz (Xf = 1000 Ω, 17.424 Mvar a 132 kV), sintonía en h = 4.7 y Q = 40.
a) XC = Xf/(1 − 1/h²), XL = XC/h², R = h·XL/Q; C, L, la sintonía, el ancho de banda (en Hz y en h, donde
|Zf| = √2·R) y la tensión de los capacitores a 50 Hz respecto de la de la barra, XC/Xf. b) Zf en h = 5. c) Barrido
de la barra 2 con el filtro: mínimo, pico paralelo y su estimación √(XC/(Xred + XL)), y |Z22| en h = 5 y en h = 7.
d) Tensión de quinta armónica con 25 A inyectados, en % de la fundamental de la barra 2 (106.27 kV, la del
capítulo 10, que el filtro no cambia), y la corriente del filtro. e) La sintonía con C un 5 % menor, el pico
paralelo con la sintonía en 5 y el máximo de la corriente del filtro por ampere inyectado.

Resultado de los apuntes: R = 5.5714 Ω, L = 150.93 mH, C = 3.0390 µF, 235 Hz, B = 5.875 Hz (h de 4.6416 a 4.7591),
1.0474; Zf(5) = 28.153∠78.59° Ω; mínimo 5.47 Ω en h = 4.704, pico 251.22 Ω en h = 4.060 (estimado 3.98), 20.55 Ω
en h = 5 y 66.1 Ω en h = 7; 513.7 V (0.48 %, contra 2.85 % con el banco y 1.79 % sin compensación) y 18.25 A en el
filtro; sintonía 4.822 con C un 5 % menor, pico en 4.25 con la sintonía en 5, 3.917 A en 204.45 Hz.
"""

import cmath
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


# Filtro sintonizado: la misma reactancia que el banco a 50 Hz (1000 Ω), sintonía en h = 4.7, calidad 40.
H_T, Q_F = 4.7, 40.0


def elementos(h_t=H_T, x_f=1 / BB, q=Q_F):
    """XC, XL (a 50 Hz) y R del filtro: XC − XL = x_f a 50 Hz, h_t·XL = XC/h_t, R = h_t·XL/q."""
    x_c = x_f / (1 - 1 / h_t**2)
    x_l = x_c / h_t**2
    return x_c, x_l, h_t * x_l / q


def z_filtro(h, x_c, x_l, r):
    """Impedancia de la rama R-L-C en serie en el orden armónico h."""
    return complex(r, x_l * h - x_c / h)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 2 * math.pi * 50
    x_c, x_l, r = elementos()
    C, L = 1 / (w * x_c), x_l / w
    f_t = 1 / (2 * math.pi * math.sqrt(L * C))

    def zf(h):
        return z_filtro(h, x_c, x_l, r)

    def media(h):
        return abs(zf(h)) - math.sqrt(2) * r

    def con_filtro(h):
        return z22(h, zf=zf(h))

    def i_filtro(h):
        return con_filtro(h) / zf(h)

    def con_sintonia_5(h):
        return z22(h, zf=z_filtro(h, *elementos(h_t=5.0)))

    h_min, z_min = pico(con_filtro, 4.3, 5.2, -1.0)
    h_pico, z_pico = pico(con_filtro, 2.5, 4.6)
    z_red = z22(1, carga=False)
    # Tensión fundamental de la barra 2 con el filtro: fuentes de Norton EG/(jXG) y ER/(jXR) a 50 Hz.
    inyectada = np.array([cmath.rect(112e3, math.radians(6)) / (1j * XG), 0, 108e3 / (1j * XR)])
    v_1 = abs(np.linalg.solve(ybus(1, zf=zf(1)), inyectada)[1])
    v_5 = 25 * con_filtro(5)
    h_i, i_max = pico(i_filtro, 3.5, 4.6)
    return {
        'XC [Ω]': x_c,
        'XL [Ω]': x_l,
        'R [Ω]': r,
        'C [µF]': C * 1e6,
        'L [mH]': L * 1e3,
        'ft [Hz]': f_t,
        'B [Hz]': f_t / Q_F,
        'h de media potencia, la menor': brentq(media, 4, H_T),
        'h de media potencia, la mayor': brentq(media, H_T, 5),
        'tensión de los capacitores / tensión de la barra': x_c / (1 / BB),
        '|Zf| en h = 5 [Ω]': abs(zf(5)),
        'fase de Zf en h = 5 [°]': math.degrees(cmath.phase(zf(5))),
        'h del mínimo': h_min,
        '|Z22| en el mínimo [Ω]': z_min,
        'h del pico': h_pico,
        '|Z22| en el pico [Ω]': z_pico,
        'h del pico estimado': math.sqrt(x_c / (z_red.imag + x_l)),
        '|Z22| en h = 5 [Ω]': abs(con_filtro(5)),
        '|Z22| en h = 7 [Ω]': abs(con_filtro(7)),
        'V2 de quinta armónica [V]': abs(v_5),
        'V2 de quinta armónica [%]': 100 * abs(v_5) / v_1,
        'V2 de quinta con el banco [%]': 100 * 25 * abs(z22(5, banco=True)) / v_1,
        'V2 de quinta sin compensación [%]': 100 * 25 * abs(z22(5)) / v_1,
        'corriente del filtro en la quinta [A]': abs(v_5 / zf(5)),
        'h de sintonía con C un 5 % menor': 1 / (w * math.sqrt(L * 0.95 * C)),
        'h del pico con la sintonía en 5': pico(con_sintonia_5, 2.5, 4.9)[0],
        'corriente máxima del filtro por ampere [A]': i_max,
        'f de la corriente máxima [Hz]': 50 * h_i,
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
