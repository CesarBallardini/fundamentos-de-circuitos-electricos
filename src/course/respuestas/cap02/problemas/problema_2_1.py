"""Problema 2.1 (Alexander y Sadiku, 3.ª ed., sección 2.2): corriente en un resistor.

Un resistor de 5 kΩ con 16 V aplicados. Ley de Ohm: i = v/R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = 16.0  # V
    R = 5e3  # Ω
    return {'i [mA]': v / R * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
