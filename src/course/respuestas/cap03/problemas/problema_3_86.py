"""Problema 3.86 (Alexander y Sadiku, 3.ª ed., sección 3.9): un transistor con resistencia de emisor.

Figura 3.122: 30 mV y 1 kΩ hasta la base (I); la base y el emisor se unen en un nodo E con 2 kΩ a tierra; la fuente
controlada 400I va del colector C al nodo E; 5 kΩ de C a tierra (vo). LTK de entrada: 30 mV = 1k·I + 2k·401I;
vo = −400I · 5k.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = 30e-3 / (1e3 + 2e3 * 401)  # A; LTK de entrada
    vo = -400 * i * 5e3  # V
    return {
        'vo [mV]': vo * 1e3,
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
