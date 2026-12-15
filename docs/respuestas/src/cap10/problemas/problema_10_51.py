"""Problema 10.51 (Alexander y Sadiku, 3.ª ed., sección 10.5): el problema 10.42 por transformación de fuentes.

Es el circuito del problema 10.42 (figura 10.86). Cada fuente de tensión con su impedancia en serie
pasa a una fuente de corriente: 20 V con j10 Ω da −j2 A en paralelo con j10 Ω, y 30∠45° V con 60 Ω da
0.5∠45° A en paralelo con 60 Ω. Todo queda en paralelo en el nodo A (el cable une A con B):
VA = (−j2 + 0.5∠45°)/(1/j10 + 1/50 + 1/(−j40) + 1/60), e Io = VA/(−j40) + (VA − 30∠45°)/60.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V2 = cmath.rect(30, math.radians(45))
    I1, I2 = 20 / (10j), V2 / 60  # fuentes de corriente equivalentes
    VA = (I1 + I2) / (1 / (10j) + 1 / 50 + 1 / (-40j) + 1 / 60)
    Io = VA / (-40j) + (VA - V2) / 60
    return {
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
