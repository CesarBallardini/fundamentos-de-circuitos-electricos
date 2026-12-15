"""Problema 19.32 (Alexander y Sadiku, 3.ª ed., sección 19.4): parámetros h y g en s de una T.

Figura 19.90: T en s: 1 Ω + 1 H en serie en la entrada (Z1 = 1 + s), 1 F en la rama común (Zc = 1/s) y 1 H en serie en
la salida (Z2 = s). h11 = Z1 + Z2 ∥ Zc = (1 + s) + s/(s² + 1), h12 = −h21 = Zc/(Zc + Z2) = 1/(s² + 1) y h22 = 1/(Z2 +
Zc) = s/(s² + 1). g = h⁻¹: Δh·(s² + 1)² = (s³ + s² + 2s + 1)·s + 1 = (s² + 1)(s² + s + 1), así que Δh = (s² + s +
1)/(s² + 1) y g11 = h22/Δh, g12 = −h12/Δh, g21 = −h21/Δh, g22 = h11/Δh, todos sobre s² + s + 1.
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
    d = [1, 0, 1]  # s² + 1, denominador común de los h
    h11 = np.polyadd(np.polymul([1, 1], d), [1, 0])  # (1 + s)(s² + 1) + s
    delta = np.polydiv(np.polyadd(np.polymul(h11, [1, 0]), [1]), d)[0]  # Δh·(s² + 1) = s² + s + 1
    return {
        'h11(s) [Ω]': frac_tex(h11, d),
        'h12(s)': frac_tex([1], d),
        'h21(s)': frac_tex([-1], d),
        'h22(s) [S]': frac_tex([1, 0], d),
        'g11(s) [S]': frac_tex([1, 0], delta),
        'g12(s)': frac_tex([-1], delta),
        'g21(s)': frac_tex([1], delta),
        'g22(s) [Ω]': frac_tex(h11, delta),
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
