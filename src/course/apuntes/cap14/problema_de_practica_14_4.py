"""Problema de práctica 14.4 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 626): un cero en el origen y un polo doble.

H(ω) = 50jω/((jω + 4)(jω + 10)²). En forma estándar, H = 0.125jω/((1 + jω/4)(1 + jω/10)²): K = 50/(4·100),
20 log K = −18.06 dB; un cero en el origen (+20 dB/década), un polo simple en 4 rad/s y uno doble en 10 rad/s
(−40 dB/década). En ω = 4 la asíntota vale 20 log(4K) = −6.02 dB.
Las pendientes son las de la asíntota de magnitud entre esquinas, de izquierda a derecha; las fases, las de
ω → 0 y ω → ∞.

Respuesta del libro: los diagramas de la figura 14.16.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    K = 50 / (4 * 10**2)
    h4 = 50j * 4 / ((4j + 4) * (4j + 10) ** 2)  # ω = 4 rad/s
    return {
        'K': K,
        'esquinas [rad/s]': [4.0, 10.0],
        'pendientes de la asíntota [dB/década]': [20.0, 0.0, -40.0],
        'fase en ω → 0 y en ω → ∞ [°]': [90.0, 90.0 - 90 - 180],
        'HdB de la asíntota en ω = 4 [dB]': 20 * math.log10(4 * K),
        'HdB exacta en ω = 4 [dB]': 20 * math.log10(abs(h4)),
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
