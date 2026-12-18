"""Problema 14.89 (Alexander y Sadiku, 3.ª ed., sección 14.10): tensión de una red alimentada con corriente.

1∠0° A hacia a; 10 Ω de a a tierra; 50 Ω en paralelo con 10 µF de a a b; 20 Ω y 4 mH de b a tierra (Vo). Con
Zab = 50/(1 + 5 × 10⁻⁴s) y Zb = 20 ∥ sL = 0.08s/(20 + 0.004s), la corriente se divide entre 10 Ω y la rama
Zab + Zb: Vo = 10·Zb/(10 + Zab + Zb). Con el denominador común (1 + 5 × 10⁻⁴s)(20 + 0.004s):
Vo = 0.8s(1 + 5 × 10⁻⁴s)/[10(1 + 5 × 10⁻⁴s)(20 + 0.004s) + 50(20 + 0.004s) + 0.08s(1 + 5 × 10⁻⁴s)].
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
    R1, R2, C, R3, L = 10.0, 50.0, 10e-6, 20.0, 4e-3
    ab = np.array([R2 * C, 1.0])  # Zab = R2/ab
    b = np.array([L, R3])  # Zb = sLR3/b
    num = R1 * np.polymul([L * R3, 0.0], ab)
    den = np.polyadd(np.polyadd(R1 * np.polymul(ab, b), R2 * b), np.polymul([L * R3, 0.0], ab))
    frecuencias = [100.0, 200.0, 500.0, 1000.0]
    return {
        'Vo(s) [V]': fraccion(num, den),
        '|Vo| en 100, 200, 500 y 1000 Hz [V]': [
            abs(np.polyval(num, 2j * math.pi * f) / np.polyval(den, 2j * math.pi * f)) for f in frecuencias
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
