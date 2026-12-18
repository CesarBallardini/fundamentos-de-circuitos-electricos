"""Problema 3.7 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un nodo con una fuente controlada por tensión.

Figura 3.56: un nodo al que entran 2 A, con 10 Ω y 20 Ω a tierra (tensión Vx) y una fuente controlada 0.2Vx que
saca corriente del nodo. LCK: 2 = Vx/10 + Vx/20 + 0.2Vx.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vx = 2 / (1 / 10 + 1 / 20 + 0.2)  # LCK
    return {
        'Vx [V]': Vx,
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
