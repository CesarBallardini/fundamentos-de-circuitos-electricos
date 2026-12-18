"""Problema 2.4 (Alexander y Sadiku, 3.ª ed., sección 2.2): un interruptor que elige el resistor.

Figura 2.68: una fuente de 3 V que el interruptor conecta a un resistor de 100 Ω (posición 1, inciso a) o a uno
de 150 Ω (posición 2, inciso b). En cada posición el circuito es la fuente con un solo resistor: i = v/R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = 3.0  # V
    return {'a) i [mA]': v / 100.0 * 1e3, 'b) i [mA]': v / 150.0 * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
