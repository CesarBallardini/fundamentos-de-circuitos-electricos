"""Problema 19.5 (Alexander y Sadiku, 3.ª ed., sección 19.2): parámetros z en s de una π.

Figura 19.69: en la entrada, 1 Ω ∥ 1 F (Ya = 1 + s); en serie, 1 Ω + 1 H (Zb = 1 + s); en la salida, 1 F (Yc = s). Los
parámetros y de la π son inmediatos, y11 = Ya + Yb, y12 = −Yb, y22 = Yb + Yc, con Yb = 1/(1 + s); z es su inversa. Con
todo multiplicado por (1 + s):

    y11 = (s² + 2s + 2)/(s + 1), y22 = (s² + s + 1)/(s + 1), y12 = −1/(s + 1),
    Δy·(s + 1)² = (s² + 2s + 2)(s² + s + 1) − 1 = (s + 1)(s³ + 2s² + 3s + 1),

así que z11 = y22/Δy = (s² + s + 1)/D, z12 = z21 = 1/D y z22 = (s² + 2s + 2)/D, con D = s³ + 2s² + 3s + 1.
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
    n11 = np.polyadd(np.polymul([1, 1], [1, 1]), [1])  # (1 + s)² + 1: y11·(s + 1)
    n22 = np.polyadd(np.polymul([1, 0], [1, 1]), [1])  # s(1 + s) + 1: y22·(s + 1)
    delta = np.polysub(np.polymul(n11, n22), [1])  # Δy·(s + 1)²
    D = np.polydiv(delta, [1, 1])[0]  # se cancela un factor (s + 1)
    return {
        'z11(s) [Ω]': frac_tex(n22, D),
        'z12(s) [Ω]': frac_tex([1], D),
        'z21(s) [Ω]': frac_tex([1], D),
        'z22(s) [Ω]': frac_tex(n11, D),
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
