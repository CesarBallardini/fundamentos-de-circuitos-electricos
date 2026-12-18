"""Problema 14.90 (Alexander y Sadiku, 3.ª ed., sección 14.10): pasaaltas RL con dos resistores.

R1 = 100 Ω en serie; L = 2 mH y R2 = 100 Ω en paralelo a la salida. Con Zp = sLR2/(sL + R2),
H = Zp/(R1 + Zp) = sLR2/(sL(R1 + R2) + R1R2) = (R2/(R1 + R2))·s/(s + ωc), un pasaaltas con
ωc = R1R2/((R1 + R2)L).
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
    R1, R2, L = 100.0, 100.0, 2e-3
    num = np.array([L * R2, 0.0])
    den = np.array([L * (R1 + R2), R1 * R2])
    return {
        'H(s)': fraccion(num, den),
        'H(0)': num[-1] / den[-1],
        'H(∞)': num[0] / den[0],
        'fc [Hz]': R1 * R2 / ((R1 + R2) * L) / (2 * math.pi),
        '|H| en 1 Hz, 1 kHz y 100 kHz': [
            abs(np.polyval(num, 2j * math.pi * f) / np.polyval(den, 2j * math.pi * f)) for f in (1.0, 1e3, 1e5)
        ],
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad» (una lista, con los valores separados por comas)."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, str):
            texto = valor
        else:
            texto = ', '.join(formato(x) for x in (valor if isinstance(valor, list) else [valor]))
        print(f'{nombre} = {texto} {unidad}'.rstrip())


def formato(x):
    """Un número con 6 cifras; un complejo como a+bj, sin las partes menores que 1e-9 del módulo."""
    if isinstance(x, complex):
        tope = 1e-9 * abs(x)
        x = complex(x.real if abs(x.real) >= tope else 0.0, x.imag if abs(x.imag) >= tope else 0.0)
    return f'{x:.6g}'


if __name__ == '__main__':
    main()
