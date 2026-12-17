"""Problema 14.48 (Alexander y Sadiku, 3.ª ed., sección 14.7): pasabajas LC de segundo orden.

1 H en serie y, a la salida, 0.25 Ω y 1 F en paralelo. Con Zp = R/(1 + sRC), H = Zp/(sL + Zp) =
R/(s²RLC + sL + R) = 1/(s² + 4s + 1): H(0) = 1 y H(∞) = 0, un pasabajas. El corte se obtiene de |H|² = 1/2, es decir
(1 − ω²)² + 16ω² = 2, o ω⁴ + 14ω² − 1 = 0: ωc² = −7 + √50.
"""

import math
import sys

import numpy as np


def numero(x):
    r"""Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8})."""
    if abs(x) < 1e-12:
        return '0'
    mantisa, _, exponente = f'{x:.4g}'.partition('e')
    return rf'{mantisa}\times 10^{{{int(exponente)}}}' if exponente else mantisa


def polinomio(c):
    """El polinomio en s de coeficientes c (del de mayor grado al independiente), en KaTeX."""
    partes = []
    for i, x in enumerate(c):
        k = len(c) - 1 - i  # grado del término
        if x == 0:
            continue
        potencia = '' if k == 0 else 's' if k == 1 else f's^{{{k}}}'
        modulo = '' if abs(x) == 1 and k > 0 else numero(abs(x))
        separador = ' ' if modulo.endswith('}') and potencia else ''
        signo = ('-' if x < 0 else '') if not partes else ('- ' if x < 0 else '+ ')
        partes.append(f'{signo}{modulo}{separador}{potencia}')
    return ' '.join(partes) if partes else '0'


def fraccion(num, den):
    """num/den en KaTeX, con el denominador mónico y los coeficientes redondeados a 12 cifras."""
    num, den = ([float(f'{x / den[0]:.12g}') for x in p] for p in (num, den))
    signo = '-' if all(x <= 0 for x in num) else ''
    if signo:
        num = [-x for x in num]
    return rf'${signo}\frac{{{polinomio(num)}}}{{{polinomio(den)}}}$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 0.25, 1.0, 1.0
    num = np.array([R])
    den = np.array([R * L * C, L, R])
    return {
        'H(s)': fraccion(num, den),
        'H(0)': num[-1] / den[-1],
        'H(∞)': 0.0,  # el numerador tiene menor grado
        'ωc [rad/s]': math.sqrt(-7 + math.sqrt(50)),  # ω⁴ + 14ω² − 1 = 0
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
