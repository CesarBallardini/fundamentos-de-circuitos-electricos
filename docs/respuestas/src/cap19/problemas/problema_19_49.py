"""Problema 19.49 (Alexander y Sadiku, 3.ª ed., sección 19.5): parámetros de transmisión en s de una π.

Figura 19.103: π en s: 1 Ω ∥ 1 F en cada puerto (Y = s + 1) y 1 F en serie (Z = 1/s). Es la cascada de tres bloques,
[1, 0; Y, 1]·[1, Z; 0, 1]·[1, 0; Y, 1] = [1 + ZY, Z; Y(2 + ZY), 1 + ZY]. Con ZY = (s + 1)/s, todo sobre s: A = D = (2s
+ 1)/s, B = 1/s y C = (s + 1)(3s + 1)/s.
"""

import sys

import numpy as np


def poli_tex(c):
    """Texto KaTeX de un polinomio de coeficientes en potencias decrecientes: [1, 4, 13] → «s^{2} + 4s + 13»."""
    grado, mayor, texto = len(c) - 1, max(abs(x) for x in c), ''
    for k, x in enumerate(c):
        if abs(x) <= 1e-10 * mayor:
            continue
        potencia = '' if k == grado else ('s' if k == grado - 1 else f's^{{{grado - k}}}')
        modulo = f'{abs(x):.4g}'
        cuerpo = modulo + potencia if modulo != '1' or not potencia else potencia
        texto += ('-' if x < 0 else '') + cuerpo if not texto else f' {"-" if x < 0 else "+"} {cuerpo}'
    return texto or '0'


def frac_tex(num, den):
    """Texto KaTeX de num/den, con el denominador mónico (los dos divididos por su primer coeficiente)."""
    num, den = np.asarray(num, dtype=float) / den[0], np.asarray(den, dtype=float) / den[0]
    if len(den) == 1:
        return f'${poli_tex(num)}$'
    return rf'$\frac{{{poli_tex(num)}}}{{{poli_tex(den)}}}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Y = [1, 1]  # s + 1
    s = [1, 0]  # denominador común
    ZYs = Y  # Z·Y·s = (s + 1)
    A = np.polyadd(s, ZYs)  # (1 + ZY)·s
    C = np.polymul(Y, np.polyadd(np.polymul([2], s), ZYs))  # Y·(2 + ZY)·s
    return {
        'A(s)': frac_tex(A, s),
        'B(s) [Ω]': frac_tex([1], s),
        'C(s) [S]': frac_tex(C, s),
        'D(s)': frac_tex(A, s),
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
