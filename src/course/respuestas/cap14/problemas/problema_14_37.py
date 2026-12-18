"""Problema 14.37 (Alexander y Sadiku, 3.ª ed., sección 14.6): impedancia de un RLC en paralelo alrededor de ω0.

Los elementos del problema 14.25 (2 kΩ, 40 mH y 1 µF) en paralelo: Y = 1/R + j(ωC − 1/ωL) y Z = 1/Y, en ω0/4,
ω0/2, ω0, 2ω0 y 4ω0, con ω0 = 1/√(LC). En ω0 la admitancia es real y Z = R.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L, C = 2e3, 40e-3, 1e-6
    omega0 = 1 / math.sqrt(L * C)
    factores = [0.25, 0.5, 1, 2, 4]
    return {
        'ω0 [rad/s]': omega0,
        'Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 [Ω]': [
            1 / complex(1 / R, f * omega0 * C - 1 / (f * omega0 * L)) for f in factores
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
