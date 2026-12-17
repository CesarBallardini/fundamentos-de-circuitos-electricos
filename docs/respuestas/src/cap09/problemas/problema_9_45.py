"""Problema 9.45 (Alexander y Sadiku, 3.ª ed., sección 9.5): dos divisores de corriente.

Fuente de 5∠0° A (0→a); a–b 2 Ω; b–0 −j2 Ω; b–c j4 Ω; c–0 −j2 Ω y 2 Ω (Io por el de 2 Ω). El 2 Ω en serie
con la fuente de corriente no influye; dos divisores de corriente dan Io.
"""

import cmath
import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Zc = par(-2j, 2)  # la impedancia conectada a c
    I_rama = 5 * -2j / (-2j + 4j + Zc)  # la parte de los 5 A que va de b hacia c
    return {'Io [A]': I_rama * -2j / (-2j + 2)}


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
