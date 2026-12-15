"""Problema 17.78 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): la cd que suma 5 % de potencia.

Con valores eficaces, P = Σ Vn²/R; la cd agrega Vcd²/R, que debe valer 0.05·P.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 5
    p = (40**2 + 20**2 + 10**2) / R
    return {'a) P [W]': p, 'b) Vcd [V]': math.sqrt(0.05 * p * R)}


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
