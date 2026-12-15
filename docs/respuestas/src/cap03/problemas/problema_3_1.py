"""Problema 3.1 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una sola tensión de nodo desconocida.

Figura 3.50: una fuente de 9 V (+ en a) y 1 kΩ llegan al nodo n, que tiene 2 kΩ a tierra (Ix hacia abajo) y 4 kΩ
hacia el nodo b, fijado en 6 V por otra fuente. LCK en n, el único nodo libre:
(vn − 9)/1k + vn/2k + (vn − 6)/4k = 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vn = (9 / 1e3 + 6 / 4e3) / (1 / 1e3 + 1 / 2e3 + 1 / 4e3)  # LCK en n
    return {
        'Ix [mA]': vn / 2e3 * 1e3,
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
