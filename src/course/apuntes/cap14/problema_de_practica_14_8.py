"""Problema de práctica 14.8 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 636): un RLC en paralelo de alta Q.

RLC en paralelo (figura 14.25) con R = 100 kΩ, L = 20 mH y C = 5 nF. ω0 = 1/√(LC); B = 1/RC; Q = ω0RC;
ω1,2 = ∓1/2RC + √((1/2RC)² + 1/LC) (14.53). Con Q = 50 vale la aproximación ω1,2 ≈ ω0 ∓ B/2.

Respuesta del libro: ω0 = 100 krad/s, ω1 = 99 krad/s, ω2 = 101 krad/s, Q = 50, B = 2 krad/s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C = 100e3, 20e-3, 5e-9
    omega0 = 1 / math.sqrt(L * C)
    a = 1 / (2 * R * C)
    raiz = math.sqrt(a * a + 1 / (L * C))
    return {
        'ω0 [krad/s]': omega0 / 1e3,
        'ω1 [krad/s]': (raiz - a) / 1e3,
        'ω2 [krad/s]': (raiz + a) / 1e3,
        'Q': omega0 * R * C,
        'B [krad/s]': 1 / (R * C) / 1e3,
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
