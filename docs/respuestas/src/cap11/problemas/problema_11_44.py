"""Problema 11.44 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja que entrega una fuente.

vs = 100 cos 2000t V alimenta, por 30 Ω y 40 µF en serie, el nodo c, del que bajan 60 mH (con ix hacia abajo)
y, por 20 Ω, una fuente de tensión controlada de 4ix. Con fasores eficaces (Vs = 100/√2 V, −j12.5 Ω, j120 Ω), LCK
en c con ix = Vc/(j120) y Vd = 4ix; la fuente entrega S = Vs·Is*.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega = 2000.0  # rad/s
    Vs = 100 / math.sqrt(2)  # V rms
    Z1 = 30 + 1 / (1j * omega * 40e-6)  # 30 Ω y 40 µF
    ZL = 1j * omega * 60e-3
    # LCK en c: (Vc − Vs)/Z1 + Vc/ZL + (Vc − 4·Vc/ZL)/20 = 0
    Vc = (Vs / Z1) / (1 / Z1 + 1 / ZL + (1 - 4 / ZL) / 20)
    Is = (Vs - Vc) / Z1
    return {'S entregada [VA]': Vs * Is.conjugate()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
