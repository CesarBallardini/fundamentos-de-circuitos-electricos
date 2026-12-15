"""Problema 10.63 (Alexander y Sadiku, 3.ª ed., sección 10.6): equivalente de Norton.

Figura 10.106: con ω = 200 rad/s: fuente de 4 cos(200t + 30°) A en paralelo con un inductor de 10 H y un resistor de
2 kΩ; de allí, un capacitor de 5 µF hasta el terminal a.

Impedancias j2000 Ω y −j1000 Ω. ZN = (j2000 ∥ 2000) − j1000; IN es la corriente por el cortocircuito, que la
división de corriente da como Is·Zp/(Zp − j1000), con Zp = j2000 ∥ 2000.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 200.0  # rad/s
    Is = cmath.rect(4, math.radians(30))
    Zp = par(1j * w * 10, 2e3)  # j2000 ∥ 2000 Ω
    ZC = 1 / (1j * w * 5e-6)  # −j1000 Ω
    ZN = Zp + ZC
    IN = Is * Zp / (Zp + ZC)
    return {
        'ZN [Ω]': ZN,
        'IN [A]': IN,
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
