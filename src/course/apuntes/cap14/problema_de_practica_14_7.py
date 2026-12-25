"""Problema de práctica 14.7 (Alexander y Sadiku, 3.ª ed., sección 14.5, p. 634): diseño de un RLC en serie con Q = 50.

RLC en serie (figura 14.21) con R = 4 Ω, L = 25 mH y una fuente de Vm = 100 V de pico. Q = ω0L/R da
ω0 = QR/L = 8000 rad/s, y ω0 = 1/√(LC) da C = 1/(ω0²L). B = R/L; ω1,2 = ∓R/2L + √((R/2L)² + ω0²) (14.33). La
potencia promedio es Vm²/2R en ω0, donde |Z| = R, y la mitad en ω1 y ω2, donde |Z| = √2·R.

Respuesta del libro: a) 0.625 µF; b) 7920, 8080 y 160 rad/s; c) 1.25, 0.625 y 0.625 kW.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, Q, Vm = 4.0, 25e-3, 50.0, 100.0
    omega0 = Q * R / L
    C = 1 / (omega0**2 * L)
    raiz = math.sqrt((R / (2 * L)) ** 2 + omega0**2)
    return {
        'C [µF]': C * 1e6,
        'ω1 [rad/s]': raiz - R / (2 * L),
        'ω2 [rad/s]': raiz + R / (2 * L),
        'B [rad/s]': R / L,
        'P en ω0 [kW]': Vm**2 / (2 * R) / 1e3,
        'P en ω1 y ω2 [kW]': Vm**2 / (4 * R) / 1e3,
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
