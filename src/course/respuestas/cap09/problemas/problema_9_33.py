"""Problema 9.33 (Alexander y Sadiku, 3.ª ed., sección 9.4): tensión del inductor de un RL serie.

Un RL serie con una fuente de 110 V; el resistor tiene 85 V. Son módulos (lecturas de voltímetro): VR y VL
están en cuadratura, así que V² = VR² + VL².
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'VL [V]': math.sqrt(110**2 - 85**2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
