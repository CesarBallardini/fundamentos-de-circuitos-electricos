"""Problema de práctica 14.3 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 625): Bode de un cero y dos polos.

H(ω) = 5(jω + 2)/(jω(jω + 10)). Sacando factor común 2 y 10 queda la forma estándar
H = (1 + jω/2)/(jω(1 + jω/10)): K = 5·2/10 = 1 (0 dB), un polo en el origen (−20 dB/década desde el comienzo), un
cero con esquina en 2 rad/s y un polo con esquina en 10 rad/s. En ω = 1 la asíntota vale 0 dB y la magnitud
exacta, 20 log|H(j1)|.
Las pendientes son las de la asíntota de magnitud entre esquinas, de izquierda a derecha; las fases, las de
ω → 0 y ω → ∞.

Respuesta del libro: los diagramas de la figura 14.14.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    K = 5 * 2 / 10
    h1 = 5 * (1j + 2) / (1j * (1j + 10))  # ω = 1 rad/s
    return {
        'K': K,
        'esquinas [rad/s]': [2.0, 10.0],
        'pendientes de la asíntota [dB/década]': [-20.0, 0.0, -20.0],  # polo en 0; +20 del cero; −20 del polo
        'fase en ω → 0 y en ω → ∞ [°]': [-90.0, -90.0 + 90 - 90],
        'HdB exacta en ω = 1 [dB]': 20 * math.log10(abs(h1)),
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
