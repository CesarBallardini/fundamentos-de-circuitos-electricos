"""Problema 11.5 (Alexander y Sadiku, 3.ª ed., sección 11.2): potencia promedio de cada elemento.

vs = 8 cos(2t − 40°) V (pico) alimenta, por 1 Ω, el nodo b, del que bajan un inductor de 3 H y la rama de 2 Ω
con un capacitor de 0.25 F. A ω = 2 rad/s, j6 Ω y −j2 Ω. Nodal en b: (Vb − Vs)/1 + Vb/(j6) + Vb/(2 − j2) = 0;
P = ½|I|²R; L y C no absorben potencia promedio.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = cmath.rect(8, math.radians(-40))  # V, pico
    omega = 2.0  # rad/s
    ZL, ZC = 1j * omega * 3, 1 / (1j * omega * 0.25)  # Ω
    Vb = Vs / (1 + 1 / ZL + 1 / (2 + ZC))  # nodal en b
    I1 = Vs - Vb  # por el resistor de 1 Ω
    I2 = Vb / (2 + ZC)  # por la rama de 2 Ω y el capacitor
    return {
        'P 1 Ω [W]': 0.5 * abs(I1) ** 2 * 1,
        'P 3 H [W]': 0.5 * abs(Vb / ZL) ** 2 * ZL.real,
        'P 2 Ω [W]': 0.5 * abs(I2) ** 2 * 2,
        'P 0.25 F [W]': 0.5 * abs(I2) ** 2 * ZC.real,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
