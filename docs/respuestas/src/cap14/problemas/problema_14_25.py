"""Problema 14.25 (Alexander y Sadiku, 3.ª ed., sección 14.5): impedancia de un RLC en serie alrededor de ω0.

RLC en serie con R = 2 kΩ, L = 40 mH y C = 1 µF: ω0 = 1/√(LC) y Z = R + j(ωL − 1/ωC), en ω0/4, ω0/2, ω0, 2ω0 y
4ω0. En ω0 las reactancias se cancelan y Z = R; a un factor f y a 1/f de ω0 las reactancias son opuestas.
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
        'Z en ω0/4, ω0/2, ω0, 2ω0, 4ω0 [Ω]': [complex(R, f * omega0 * L - 1 / (f * omega0 * C)) for f in factores],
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
