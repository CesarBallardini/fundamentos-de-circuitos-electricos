"""Problema 3.21 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente controlada en serie con un resistor.

Figura 3.70: 3 mA que entran a v1; 4 kΩ de v1 a v2; de v1 a v2 también 2 kΩ en serie con la fuente controlada 3vo
(+ del lado de v2); 1 kΩ de v2 a tierra (vo = v2). Toda la corriente de la fuente llega a v2 y baja por el 1 kΩ:
v2 = 3 mA · 1 kΩ. El nodo X entre el 2 kΩ y la fuente vale vX = v2 − 3vo = −2v2; LCK en v1:
(v1 − v2)/4k + (v1 − vX)/2k = 3 mA.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v2 = 3e-3 * 1e3  # toda la corriente de la fuente baja por el 1 kΩ
    vX = v2 - 3 * v2  # la fuente controlada, con vo = v2
    v1 = (3e-3 + v2 / 4e3 + vX / 2e3) / (1 / 4e3 + 1 / 2e3)  # LCK en v1
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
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
