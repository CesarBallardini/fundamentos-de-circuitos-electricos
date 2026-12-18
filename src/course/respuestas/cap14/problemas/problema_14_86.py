"""Problema 14.86 (Alexander y Sadiku, 3.ª ed., sección 14.10): corriente de una red con una fuente controlada.

100∠0° V con 1 kΩ hasta a; 0.5 µF de a a tierra (Vo); 1 kΩ de a a b; una fuente de corriente 0.1Vo hacia b;
1 kΩ de b a c y 1 mH de c a tierra (la corriente I). Nodal en s: en c, Vc = Vb·sL/(sL + R) e I = Vb/(sL + R);
en b, Vb = Va(0.1R + 1)(sL + R)/(sL + 2R); en a, Va[(2 + sRC)(sL + 2R) − (0.1R + 1)(sL + R)] = 100(sL + 2R).
Así, I = 100(0.1R + 1)/[(2 + sRC)(sL + 2R) − (0.1R + 1)(sL + R)], que se evalúa en 1 Hz, 100 Hz, 1 kHz y
10 kHz. (La fuente controlada realimenta positivamente y I(s) tiene un polo en el semiplano derecho; véase la nota.)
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
    R, C, L, g, V = 1e3, 0.5e-6, 1e-3, 0.1, 100.0
    num = np.array([V * (g * R + 1)])
    den = np.polysub(np.polymul([R * C, 2.0], [L, 2 * R]), (g * R + 1) * np.array([L, R]))
    frecuencias = [1.0, 100.0, 1e3, 10e3]
    return {
        'I(s) [A]': fraccion(num, den),
        'I en 1 Hz, 100 Hz, 1 kHz y 10 kHz [A]': [
            complex(np.polyval(num, 2j * math.pi * f) / np.polyval(den, 2j * math.pi * f)) for f in frecuencias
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
