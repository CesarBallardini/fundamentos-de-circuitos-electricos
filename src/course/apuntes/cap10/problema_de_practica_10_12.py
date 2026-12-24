"""Problema de práctica 10.12 (Alexander y Sadiku, 3.ª ed., sección 10.7, p. 432): no inversor con un capacitor.

Figura 10.34: vs en la entrada no inversora; de la entrada inversora, R a tierra y, hacia la salida vo, R y C en
paralelo. R = 10 kΩ, C = 1 µF, ω = 1000 rad/s.

Planteo: ganancia del no inversor con impedancias, G = 1 + Zf/Zg, con Zg = R y Zf = R ∥ 1/(jωC) = R/(1 + jωRC);
ωRC = 10, así que G = 1 + 1/(1 + j10).

Respuesta del libro: 1.015 y −5.599°.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, C, w = 10e3, 1e-6, 1000.0
    Zf = R / (1 + 1j * w * R * C)
    G = 1 + Zf / R
    return {'G': G, '|G|': abs(G), 'fase [°]': math.degrees(cmath.phase(G))}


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
