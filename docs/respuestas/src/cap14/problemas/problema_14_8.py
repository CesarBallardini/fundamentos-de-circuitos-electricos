"""Problema 14.8 (Alexander y Sadiku, 3.ª ed., sección 14.3): ganancia en dB y fase en ω = 1 rad/s.

Cuatro funciones evaluadas en jω = j: a) 0.05; b) 125; c) 10jω/(2 + jω); d) 3/(1 + jω) + 6/(2 + jω). De cada
una, HdB = 20·log10|H| y la fase, el ángulo de H en grados.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    jw = 1j  # ω = 1 rad/s
    valores = {'a': 0.05, 'b': 125, 'c': 10 * jw / (2 + jw), 'd': 3 / (1 + jw) + 6 / (2 + jw)}
    resultado = {}
    for parte, h in valores.items():
        resultado[f'{parte}) HdB [dB]'] = 20 * math.log10(abs(h))
        resultado[f'{parte}) fase [°]'] = math.degrees(cmath.phase(h))
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
