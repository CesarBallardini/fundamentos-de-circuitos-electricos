"""Problema de práctica 14.5 (Alexander y Sadiku, 3.ª ed., sección 14.4, p. 628): un polo en cero y uno cuadrático.

H(s) = 10/(s(s² + 80s + 400)), con s² + 80s + 400 = 400(1 + 2ζ(jω/ωn) + (jω/ωn)²): ωn = √400 = 20 rad/s y
2ζωn = 80, es decir ζ = 2; K = 10/400 = 0.025 (−32.04 dB). Con ζ > 1 el polo cuadrático es
un par de polos reales, en −40 ± √1200. En ω = 1 la asíntota vale 20 log K.
Las pendientes son las de la asíntota de magnitud entre esquinas, de izquierda a derecha; las fases, las de
ω → 0 y ω → ∞.

Respuesta del libro: los diagramas de la figura 14.18 (−20 y −60 dB/década; −32 dB en ω = 1).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    b, c = 80.0, 400.0  # s² + bs + c
    omega_n = math.sqrt(c)
    K = 10 / c
    raiz = math.sqrt(b * b - 4 * c)
    h1 = 10 / (1j * ((1j) ** 2 + b * 1j + c))  # ω = 1 rad/s
    return {
        'K': K,
        'ωn [rad/s]': omega_n,
        'ζ': b / (2 * omega_n),
        'polos del factor cuadrático': [(-b + raiz) / 2, (-b - raiz) / 2],
        'pendientes de la asíntota [dB/década]': [-20.0, -60.0],
        'fase en ω → 0 y en ω → ∞ [°]': [-90.0, -270.0],
        'HdB de la asíntota en ω = 1 [dB]': 20 * math.log10(K),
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
