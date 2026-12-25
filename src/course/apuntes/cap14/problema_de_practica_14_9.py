"""Problema de práctica 14.9 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 637): resonancia fuera de 1/√(LC).

Figura 14.29: la fuente Vm cos ωt alimenta una bobina de 1 H en serie con el paralelo de 0.2 F y 10 Ω. La
impedancia de entrada es Z = jω + 10/(1 + j2ω); su parte imaginaria, ω − 20ω/(1 + 4ω²), se anula (fuera de ω = 0)
cuando 1 + 4ω² = 20, es decir ω0 = √(19/4). En ω0, Z = 10/(1 + 4ω0²) = 0.5 Ω, resistiva.

Respuesta del libro: 2.179 rad/s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    omega0 = math.sqrt((20 - 1) / 4)
    z = 1j * omega0 + 10 / (1 + 2j * omega0)
    return {'ω0 [rad/s]': omega0, 'Z en ω0 [Ω]': z.real}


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
