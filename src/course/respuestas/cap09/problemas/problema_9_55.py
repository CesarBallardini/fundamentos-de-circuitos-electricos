"""Problema 9.55 (Alexander y Sadiku, 3.ª ed., sección 9.5): una impedancia desconocida.

20∠−90° V; a–b 12 Ω; b–0 −j4 Ω; b–c Z desconocida; c–0 j8 Ω con Vo = 4∠0° V. La corriente de Z es
IZ = Vo/j8; la LCK en b da Vb, y Z = (Vb − Vo)/IZ.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vo = 4.0
    Iz = Vo / 8j
    Vb = (fasor(20, -90) / 12 - Iz) / (1 / 12 + 1 / -4j)  # LCK en b
    return {'Z [Ω]': (Vb - Vo) / Iz}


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
