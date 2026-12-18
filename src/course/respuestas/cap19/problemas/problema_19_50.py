"""Problema 19.50 (Alexander y Sadiku, 3.ª ed., sección 19.5): parámetros de transmisión inversa en s.

Figura 19.104: T en s: 2 Ω en serie, 1/4 F en derivación y 1 H en serie. [V2; I2] = [t]·[V1; −I1] es la ecuación de
transmisión de la red vista desde el puerto 2, así que [t] es el producto de los bloques en el orden inverso: 1 H en
serie (s), s/4 en derivación y 2 Ω en serie: [1, s; 0, 1]·[1, 0; s/4, 1] = [1 + s²/4, s; s/4, 1], y por [1, 2; 0, 1], a
= 1 + s²/4, b = 2·a + s, c = s/4 y d = 2·s/4 + 1.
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
    a = np.polyadd([0.25, 0, 0], [1])  # 1 + s²/4
    b = np.polyadd(np.polymul([2], a), [1, 0])  # 2a + s
    c = [0.25, 0]  # s/4
    d = np.polyadd(np.polymul([2], c), [1])  # 2c + 1
    return {
        'a(s)': frac_tex(a, [1]),
        'b(s) [Ω]': frac_tex(b, [1]),
        'c(s) [S]': frac_tex(c, [1]),
        'd(s)': frac_tex(d, [1]),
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
