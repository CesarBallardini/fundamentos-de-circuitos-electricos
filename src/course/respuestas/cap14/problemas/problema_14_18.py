"""Problema 14.18 (Alexander y Sadiku, 3.ª ed., sección 14.4): magnitud y fase de una H de tercer orden.

H(s) = (7s² + s + 4)/(s³ + 8s² + 14s + 5), entre 0 y 10 rad/s. En lugar del gráfico (que el libro pide a MATLAB)
se dan H(0) = 4/5, |H| en dB y la fase en algunas pulsaciones, y el mínimo de |H|, que produce el par de ceros
complejos poco amortiguados (ωn = √(4/7), ζ ≈ 0.09): se busca en una grilla de 90 001 puntos entre 0.3 y
1.2 rad/s.
"""

import cmath
import math
import sys

import numpy as np

NUM = [7.0, 1.0, 4.0]
DEN = [1.0, 8.0, 14.0, 5.0]
OMEGAS = [0.5, 0.75, 1.0, 2.0, 5.0, 10.0]


def h(omega):
    """H(jω), para un ω o un arreglo de ω."""
    s = 1j * np.asarray(omega)
    return np.polyval(NUM, s) / np.polyval(DEN, s)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    grilla = np.linspace(0.3, 1.2, 90001)
    minimo = float(grilla[np.argmin(np.abs(h(grilla)))])
    return {
        'H(0)': NUM[-1] / DEN[-1],
        'ω [rad/s]': OMEGAS,
        '|H| [dB]': [20 * math.log10(abs(h(w))) for w in OMEGAS],
        'fase [°]': [math.degrees(cmath.phase(h(w))) for w in OMEGAS],
        'ω del mínimo de |H| [rad/s]': minimo,
        '|H| mínimo [dB]': 20 * math.log10(abs(h(minimo))),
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
