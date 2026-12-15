"""Problema 10.32 (Alexander y Sadiku, 3.ª ed., sección 10.3): fuente de tensión controlada por tensión.

Figura 10.80: fuente de 4∠−30° A que entra en el nodo A; de A a tierra 2 Ω (tensión Vo); de A a B un inductor de
j4 Ω; en B una fuente controlada 3Vo con el − arriba, de modo que VB = −3Vo, y de B a tierra −j2 Ω (corriente
Io, hacia abajo).

Con VB fijado por la fuente, alcanza la LCK en A: Is = Vo/2 + (Vo + 3Vo)/(j4). Luego Io = VB/(−j2).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = cmath.rect(4, math.radians(-30))
    Vo = Is / (1 / 2 + (1 + 3) / (4j))  # nodo A, con VB = −3Vo
    Io = -3 * Vo / (-2j)
    return {
        'Vo [V]': Vo,
        'Io [A]': Io,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
