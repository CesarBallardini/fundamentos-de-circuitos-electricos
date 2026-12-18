"""Problema 7.21 (Alexander y Sadiku, 3.ª ed., sección 7.3): resistor que fija la energía de un inductor.

60 V y 40 Ω llegan al nodo a; de a, 80 Ω van a tierra y R lleva al inductor de 2 H. Para que el inductor guarde
1 J en régimen, Li²/2 = 1 J da i = 1 A. Con el Thevenin en a (60·80/120 V, 40 ∥ 80 Ω) y el inductor en
cortocircuito, i = VTh/(RTh + R), y R = VTh/i − RTh.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = math.sqrt(2.0 * 1.0 / 2.0)  # A: Li²/2 = 1 J con L = 2 H
    VTh = 60.0 * 80.0 / (40.0 + 80.0)
    RTh = par(40.0, 80.0)
    return {'R [Ω]': VTh / i - RTh}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
