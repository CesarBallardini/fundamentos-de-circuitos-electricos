"""Problema 19.23 (Alexander y Sadiku, 3.ª ed., sección 19.3): parámetros y en s y respuesta a un escalón.

Figura 19.84: a) π en s: 1 Ω en la entrada (Ya = 1), 1 F ∥ 1 Ω en serie (Yb = s + 1) y 1 H en la salida (Yc = 1/s): y11
= Ya + Yb = s + 2, y12 = y21 = −Yb y y22 = Yb + Yc = (s² + s + 1)/s.

b) Fuente 2u(t), Vs = 2/s, con 1 Ω en serie y carga de 2 Ω: con V1 = Vs − I1 e I2 = −V2/2 en las ecuaciones y, V2 =
Vs·(−y21)/[(1 + y11)(y22 + 1/2) − y12·y21]. Multiplicado por s, el denominador es (s + 3)(s² + 1.5s + 1) − s(s + 1)² =
2.5s² + 4.5s + 3, y la s de Vs se cancela: V2 = 2(s + 1)/(2.5s² + 4.5s + 3).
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
    y11, y12, y22, y22_den = [1, 2], [-1, -1], [1, 1, 1], [1, 0]  # y22 = (s² + s + 1)/s
    # s·[(1 + y11)(y22 + 1/2) − y12·y21] = (s + 3)(s² + 1.5s + 1) − s(s + 1)²
    den = np.trim_zeros(np.polysub(np.polymul([1, 3], [1, 1.5, 1]), np.polymul([1, 0], np.polymul(y12, y12))), 'f')
    V2_num = np.polymul([2], np.negative(y12))  # Vs·(−y21)·s = 2(s + 1)
    return {
        'a) y11(s) [S]': frac_tex(y11, [1]),
        'a) y12(s) [S]': frac_tex(y12, [1]),
        'a) y21(s) [S]': frac_tex(y12, [1]),
        'a) y22(s) [S]': frac_tex(y22, y22_den),
        'b) V2(s)': frac_tex(V2_num, den),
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
