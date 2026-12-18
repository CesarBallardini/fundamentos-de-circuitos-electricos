"""Problema 10.64 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalente de Norton entre dos nodos.

Figura 10.107: la fuente de 3∠60° A alimenta dos ramas en paralelo: 60 Ω en serie con j80 Ω (el terminal a entre
ambos) y 40 Ω en serie con −j30 Ω (el terminal b entre ambos).

Con la fuente abierta, entre a y b quedan 60 + 40 Ω en paralelo con j80 − j30 Ω: ZN = 100 ∥ j50. A circuito
abierto, la corriente se reparte entre las dos ramas; Vth = Va − Vb = j80·I1 − (−j30)·I2, e IN = Vth/ZN.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = cmath.rect(3, math.radians(60))
    Z1, Z2 = 60 + 80j, 40 - 30j  # las dos ramas
    I1 = Is * Z2 / (Z1 + Z2)  # división de corriente
    I2 = Is * Z1 / (Z1 + Z2)
    Vth = 80j * I1 - (-30j) * I2
    ZN = par(100, 50j)
    return {
        'ZN [Ω]': ZN,
        'IN [A]': Vth / ZN,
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
