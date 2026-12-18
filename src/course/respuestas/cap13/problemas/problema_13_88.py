"""Problema 13.88 (Alexander y Sadiku, 3.ª ed., sección 13.9): corriente y potencia de un reductor.

Reductor con n = 0.1: 12.6 V (eficaz) en la carga resistiva y 2.5 A (eficaz) en el primario. I2 = I1/n y
P = V2·I2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    I2 = 2.5 / 0.1
    return {'I2 [A]': I2, 'P [W]': 12.6 * I2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
