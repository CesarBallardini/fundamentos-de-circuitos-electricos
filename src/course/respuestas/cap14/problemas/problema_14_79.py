"""Problema 14.79 (Alexander y Sadiku, 3.ª ed., sección 14.9): Zen con una fuente dependiente, escalada.

5 Ω en serie hasta a; entre a y b, 4 Ω en paralelo con una fuente 3Vo (+ en a); 0.1 F de b a c y 2 H de c a
tierra (Vo). La fuente fija V(a) − V(b) = 3Vo, así que el resistor de 4 Ω no cambia Zen; con I la corriente de
entrada, Vo = sL·I y Zen = R + 3sL + 1/(sC) + sL = (4L·s² + R·s + 1/C)/s.
b) Con Km = 10 y Kf = 100: R' = 50 Ω, L' = 0.2 H y C' = 10⁻⁴ F. Im Zen = 0 donde 4L'ω² = 1/C'.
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


def zen(r, ind, cap):
    """Zen(s) = (4L·s² + R·s + 1/C)/s, como (numerador, denominador)."""
    return np.array([4 * ind, r, 1 / cap]), np.array([1.0, 0.0])


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 5.0, 2.0, 0.1
    Km, Kf = 10, 100
    R2, L2, C2 = R * Km, L * Km / Kf, C / (Km * Kf)
    return {
        'a) Zen(s) [Ω]': fraccion(*zen(R, L, C)),
        'b) Zen(s) [Ω]': fraccion(*zen(R2, L2, C2)),
        'b) ω0 [rad/s]': math.sqrt(1 / (4 * L2 * C2)),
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
