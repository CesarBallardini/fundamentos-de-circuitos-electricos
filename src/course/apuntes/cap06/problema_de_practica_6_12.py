"""Problema de práctica 6.12 (Alexander y Sadiku, 3.ª ed., sección 6.5, p. 233): inductores con corrientes iniciales.

Figura 6.34: la corriente i entra al paralelo de 3 H (i2) y 6 H (i1), con tensión v1, y sigue por un inductor de
8 H (v2); v es la tensión total. Datos: i1 = 0.6 e^(−2t) A e i(0) = 1.4 A. v1 = 6 di1/dt; i2 se obtiene integrando
v1 con (6.21) desde i2(0); i = i1 + i2; v2 = 8 di/dt.

Respuesta del libro: a) 0.8 A; b) −0.4 + 1.2e^(−2t) A, −0.4 + 1.8e^(−2t) A; c) −36e^(−2t), −7.2e^(−2t) y
−28.8e^(−2t) V (errata: en ese orden son v, v1 y v2, ver los apuntes).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    I1, a = 0.6, 2.0  # i1 = I1·e^(−a t)
    i2_0 = 1.4 - I1  # A, LCK en t = 0
    V1 = -6.0 * a * I1  # v1 = 6 di1/dt = V1·e^(−a t)
    # i2 = i2(0) + (1/3)∫ v1 = i2(0) + V1/(3a)·(1 − e^(−a t)): constante y coeficiente de la exponencial.
    i2_k, i2_e = i2_0 + V1 / (3.0 * a), -V1 / (3.0 * a)
    i_k, i_e = i2_k, i2_e + I1  # i = i1 + i2
    V2 = -8.0 * a * i_e  # v2 = 8 di/dt

    def e(t):
        return math.exp(-a * t)

    return {
        'a) i2(0) [A]': i2_0,
        'b) i2(t) [A]': f'${i2_k:g}+{i2_e:g}e^{{-2t}}$',
        'b) i(t) [A]': f'${i_k:g}+{i_e:g}e^{{-2t}}$',
        'c) v1(t) [V]': f'${V1:g}e^{{-2t}}$',
        'c) v2(t) [V]': f'${V2:g}e^{{-2t}}$',
        'c) v(t) [V]': f'${V1 + V2:g}e^{{-2t}}$',
        'i1(0.5 s) [A]': I1 * e(0.5),
        'i2(0.5 s) [A]': i2_k + i2_e * e(0.5),
        'v(0.5 s) [V]': (V1 + V2) * e(0.5),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
