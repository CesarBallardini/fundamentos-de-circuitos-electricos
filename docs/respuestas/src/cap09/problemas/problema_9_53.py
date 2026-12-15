"""Problema 9.53 (Alexander y Sadiku, 3.ª ed., sección 9.5): corriente de una fuente con análisis nodal.

60∠−30° V; a–b 2 Ω (Io); b–c −j2 Ω; c–d j6 Ω; b–d 4 Ω; c–0 8 Ω; d–0 10 Ω. Con la fuente y su 2 Ω pasados
a equivalente de Norton (Vs/2 entrando a b), las ecuaciones de nodo en b, c y d dan Vb, e Io = (Vs − Vb)/2.
"""

import cmath
import math
import sys

import numpy as np


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = fasor(60, -30)
    yc, yl = 1 / -2j, 1 / 6j  # admitancias de −j2 Ω y j6 Ω
    # fmt: off
    #             Vb                Vc                Vd
    Y = np.array([[1 / 2 + yc + 1 / 4, -yc,               -1 / 4],
                  [-yc,                yc + yl + 1 / 8,   -yl],
                  [-1 / 4,             -yl,               1 / 4 + yl + 1 / 10]])
    # fmt: on
    Vb, _, _ = np.linalg.solve(Y, np.array([Vs / 2, 0, 0]))
    return {'Io [A]': complex((Vs - Vb) / 2)}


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
