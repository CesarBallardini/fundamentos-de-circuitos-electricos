"""Problema 10.7 (Alexander y Sadiku, 3.ª ed., sección 10.2): un nodo con dos fuentes.

Figura 10.56: fuente de 120∠−15° V con 40 Ω y j20 Ω en serie hasta el nodo V; de V salen a tierra una fuente de
6∠30° A, un capacitor de −j30 Ω y un resistor de 50 Ω.

LCK en V: (120∠−15° − V)/(40 + j20) = 6∠30° + V/(−j30) + V/50.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(120, math.radians(-15))
    Is = cmath.rect(6, math.radians(30))
    Zs = 40 + 20j
    V = (Vs / Zs - Is) / (1 / Zs + 1 / (-30j) + 1 / 50)
    return {
        'V [V]': V,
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
