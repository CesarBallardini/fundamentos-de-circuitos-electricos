"""Problema 19.74 (Alexander y Sadiku, 3.ª ed., sección 19.7): parámetros de transmisión en s de una escalera.

Figura 19.120: escalera en s: 1 Ω en derivación, 1 H en serie, 1 F en derivación, 1 H en serie y 1 Ω ∥ 1 F en la
salida. Es la cascada de cinco bloques de 19.43, [1, 0; Y, 1] para cada derivación y [1, Z; 0, 1] para cada rama serie;
todos los elementos son polinomios en s.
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


def serie(z):
    """Matriz de transmisión de una impedancia z en serie (polinomios en s)."""
    return [[[1.0], z], [[0.0], [1.0]]]


def derivacion(y):
    """Matriz de transmisión de una admitancia y en derivación (polinomios en s)."""
    return [[[1.0], [0.0]], [y, [1.0]]]


def cascada(*bloques):
    """Producto de matrices de transmisión de 2 × 2 cuyos elementos son polinomios."""
    total = bloques[0]
    for b in bloques[1:]:
        total = [
            [np.polyadd(np.polymul(total[i][0], b[0][j]), np.polymul(total[i][1], b[1][j])) for j in range(2)]
            for i in range(2)
        ]
    return total


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    s = [1.0, 0.0]  # Z de 1 H y Y de 1 F
    T = cascada(derivacion([1.0]), serie(s), derivacion(s), serie(s), derivacion([1.0, 1.0]))
    return {
        'A(s)': frac_tex(T[0][0], [1]),
        'B(s) [Ω]': frac_tex(T[0][1], [1]),
        'C(s) [S]': frac_tex(T[1][0], [1]),
        'D(s)': frac_tex(T[1][1], [1]),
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
