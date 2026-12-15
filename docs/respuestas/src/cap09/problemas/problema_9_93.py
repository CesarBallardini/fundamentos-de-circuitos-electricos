"""Problema 9.93 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): corriente de una carga tras una línea.

Fuente de 115∠0° V con Zs = 1 + j0.5 Ω, dos conductores de 0.4 + j0.3 Ω y la carga 23.2 + j18.9 Ω: todo
en serie, IL = Vs/(Zs + 2Zl + ZL).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Zs, Zl, ZL = 1 + 0.5j, 0.4 + 0.3j, 23.2 + 18.9j
    return {'IL [A]': 115 / (Zs + 2 * Zl + ZL)}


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
