"""Problema 19.19 (Alexander y Sadiku, 3.ª ed., sección 19.3): parámetros y en s con un capacitor y una bobina.

Figura 19.80: un capacitor de 1 F en el puerto 1, una bobina de 1 H en el puerto 2 y, entre ellos, 1 Ω en la línea de
arriba y otro en la de abajo. Con el puerto 2 en corto, la bobina queda en corto y el puerto 1 ve el capacitor en
paralelo con los dos resistores en serie: y11 = sC + 1/R, con R = 2 Ω, e y21 = −1/R. Con el puerto 1 en corto, y22 =
1/(sL) + 1/R = (s/R + 1/L)/s e y12 = −1/R.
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
    C, L, R = 1.0, 1.0, 1.0 + 1.0  # R: los dos resistores en serie
    return {
        'y11(s) [S]': frac_tex([C, 1 / R], [1]),
        'y12(s) [S]': frac_tex([-1 / R], [1]),
        'y21(s) [S]': frac_tex([-1 / R], [1]),
        'y22(s) [S]': frac_tex([1 / R, 1 / L], [1, 0]),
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
