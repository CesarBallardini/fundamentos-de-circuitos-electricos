"""Problema 10.42 (Alexander y Sadiku, 3.ª ed., sección 10.4): superposición de dos fuentes de la misma frecuencia.

Figura 10.87: fuente de 20∠0° V con j10 Ω en serie hasta el nodo A; de A a tierra 50 Ω; un cable lleva la
corriente Io de A al nodo B, del que bajan −j40 Ω y una rama de 60 Ω en serie con una fuente de 30∠45° V.

El cable une A y B en un solo nodo, de tensión V: LCK, (V1 − V)/(j10) = V/50 + V/(−j40) + (V − V2)/60; e
Io = V/(−j40) + (V − V2)/60. Superposición: Io' con la fuente de 30∠45° V en corto e Io'' con la de 20 V en
corto; Io es la suma.
"""

import cmath
import math
import sys


def corriente(v1, v2):
    """Io con las fuentes v1 (20∠0° V) y v2 (30∠45° V): el nodo A–B y la corriente del cable."""
    V = (v1 / (10j) + v2 / 60) / (1 / (10j) + 1 / 50 + 1 / (-40j) + 1 / 60)
    return V / (-40j) + (V - v2) / 60


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V2 = cmath.rect(30, math.radians(45))
    Io1 = corriente(20, 0)  # sólo la fuente de 20 V
    Io2 = corriente(0, V2)  # sólo la fuente de 30∠45° V
    return {
        "Io' [A]": Io1,
        "Io'' [A]": Io2,
        'Io [A]': Io1 + Io2,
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
