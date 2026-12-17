"""Problema 9.52 (Alexander y Sadiku, 3.ª ed., sección 9.5): la fuente de corriente que da una tensión dada.

Is (0→a); a–0 10 Ω; a–b −j5 Ω; b–0 5 Ω y j5 Ω, con Vo = 8∠30° V en b. La corriente de la rama b resulta de
Vo, Va = Vo − j5·Ib, y la LCK en a da Is.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vo = fasor(8, 30)
    Ib = Vo * (1 / 5 + 1 / 5j)  # la que baja por 5 Ω y j5 Ω
    Va = Vo + Ib * -5j
    return {'Is [A]': Va / 10 + Ib}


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
