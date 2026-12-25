"""Problema de práctica 14.12 (Alexander y Sadiku, 3.ª ed., sección 14.8, p. 647): un pasaaltas activo de ganancia 5.

Pasaaltas inversor de la figura 14.43: Ri y Ci en serie en la entrada, Rf en la realimentación;
H = −(Rf/Ri)·jωRiCi/(1 + jωRiCi). La ganancia de alta frecuencia es Rf/Ri = 5 y el corte, ωc = 1/(RiCi), con
Ci = 0.1 µF y fc = 2 kHz: Ri = 1/(2πfcCi) y Rf = 5Ri. Comprobación: |H| en 1 MHz (500 fc) y el corte del circuito.

Respuesta del libro: Ri = 800 Ω y Rf = 4 kΩ (redondeadas; sin redondear, 795.8 Ω y 3.979 kΩ).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Ci, fc, ganancia = 0.1e-6, 2e3, 5.0
    Ri = 1 / (2 * math.pi * fc * Ci)
    Rf = ganancia * Ri
    x = 1e6 / fc  # ω/ωc en 1 MHz
    return {
        'Ri [Ω]': Ri,
        'Rf [kΩ]': Rf / 1e3,
        '|H| en 1 MHz': Rf / Ri * x / math.sqrt(1 + x * x),
        'fc [kHz]': 1 / (2 * math.pi * Ri * Ci) / 1e3,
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
