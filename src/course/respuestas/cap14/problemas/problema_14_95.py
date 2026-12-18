"""Problema 14.95 (Alexander y Sadiku, 3.ª ed., sección 14.12): sintonía de una antena con un capacitor variable.

Circuito en serie con un capacitor de 40 a 360 pF y una bobina de 240 µH con 12 Ω. f0 = 1/(2π√(LC)) es mínima
con 360 pF y máxima con 40 pF; Q = ω0L/R en cada extremo.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, R = 240e-6, 12.0
    extremos = [1 / math.sqrt(L * C) for C in (360e-12, 40e-12)]
    return {
        'a) f mínima y máxima [Hz]': [w / (2 * math.pi) for w in extremos],
        'b) Q en cada extremo': [w * L / R for w in extremos],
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
