"""Problema 14.59 (Alexander y Sadiku, 3.ª ed., sección 14.7): rechazabanda visto a través de un Thevenin.

La fuente Vi con 6 Ω en serie, 4 Ω a tierra y, en paralelo con ellos, la rama de 4 µF en serie con 1 mH (la
salida). La fuente con los dos resistores es un Thevenin de 0.4Vi detrás de R = 6 ∥ 4 = 2.4 Ω, y con la rama LC,
Z = sL + 1/sC, H = 0.4Z/(R + Z) = 0.4(s²LC + 1)/(s²LC + sRC + 1) = 0.4(s² + ω0²)/(s² + sB + ω0²): un
rechazabanda con ω0 = 1/√(LC) y B = R/L.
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
    R, L, C = 6 * 4 / (6 + 4), 1e-3, 4e-6
    omega0, B = 1 / math.sqrt(L * C), R / L
    num = 0.4 * np.array([L * C, 0.0, 1.0])
    den = np.array([L * C, R * C, 1.0])
    return {
        'ω0 [rad/s]': omega0,
        'B [rad/s]': B,
        'f0 [Hz]': omega0 / (2 * math.pi),
        'B [Hz]': B / (2 * math.pi),
        'H(s)': fraccion(num, den),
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
