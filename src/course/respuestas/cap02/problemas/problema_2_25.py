"""Problema 2.25 (Alexander y Sadiku, 3.ª ed., sección 2.4): una fuente controlada entre dos redes.

Figura 2.89: la fuente de 5 mA alimenta un resistor de 10 kΩ, sobre el que está Vo. La fuente controlada
0.01Vo (la ganancia se toma en A/V) alimenta 5 kΩ y 20 kΩ en paralelo. Se piden corriente, tensión y potencia del
resistor de 20 kΩ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vo = 5e-3 * 10e3  # V
    v = 0.01 * Vo * (5e3 * 20e3 / (5e3 + 20e3))  # tensión del paralelo, V
    return {'i 20 kΩ [A]': v / 20e3, 'v 20 kΩ [V]': v, 'p 20 kΩ [W]': v**2 / 20e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
