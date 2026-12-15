"""Ejemplo 10.8 (Alexander y Sadiku, 3.ª ed., sección 10.6, pp. 426–428): equivalente de Thevenin de un puente.

Circuito de la figura 10.22: fuente de 120∠75° V entre d (+) y f; por la izquierda, −j6 Ω de d a e y
8 Ω de e a f; por la derecha, 4 Ω de d a c y j12 Ω de c a f; el terminal a es e y el b es c.

Con la fuente en corto, Zth = (−j6 ∥ 8) + (4 ∥ j12). Con f como referencia, cada rama es un divisor:
Vth = Ve − Vc.

Respuesta del libro: Zth = 6.48 − j2.64 Ω, Vth = 37.95∠220.31° V (es decir, 37.95∠−139.69° V).
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = cmath.rect(120, math.radians(75))
    Zth = par(-6j, 8) + par(4, 12j)
    Ve = Vs * 8 / (8 - 6j)
    Vc = Vs * 12j / (4 + 12j)
    Vth = Ve - Vc
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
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
