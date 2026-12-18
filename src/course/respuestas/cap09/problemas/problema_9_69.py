"""Problema 9.69 (Alexander y Sadiku, 3.ª ed., sección 9.7): una escalera dada con admitancias.

2 S en serie hasta a; a–0 j5 S; a–b 1 S y −j3 S en serie; b–0 j1 S; b–c −j2 S; c–0 4 S. Con admitancias,
en paralelo se suman y en serie se combinan como resistencias en paralelo.
"""

import cmath
import math
import sys


def serie(*admitancias):
    """Admitancia equivalente de admitancias en serie: la inversa de la suma de sus inversas."""
    return 1 / sum(1 / y for y in admitancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Yb = 1j + serie(-2j, 4)  # la admitancia conectada a b
    Ya = 5j + serie(1, -3j, Yb)  # la admitancia conectada a a
    return {'Yeq [S]': serie(2, Ya)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
