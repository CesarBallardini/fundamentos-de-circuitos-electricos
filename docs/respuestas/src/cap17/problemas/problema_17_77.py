"""Problema 17.77 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): período, promedio y valor eficaz.

v = −2 + 10 cos 4t + 8 cos 6t + 6 cos 8t − 5 sen 4t − 3 sen 6t − sen 8t V. ω0 = mcd(4, 6, 8) = 2 rad/s y
T = 2π/ω0; el promedio es la cd; Vef² = a0² + Σ(an² + bn²)/2.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    an = [10, 8, 6]  # cos 4t, 6t, 8t
    bn = [-5, -3, -1]  # sen 4t, 6t, 8t
    w0 = math.gcd(4, 6, 8)
    return {
        'a) T [s]': 2 * math.pi / w0,
        'b) Vprom [V]': -2.0,
        'c) Vef [V]': math.sqrt((-2) ** 2 + sum(a**2 + b**2 for a, b in zip(an, bn, strict=True)) / 2),
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
