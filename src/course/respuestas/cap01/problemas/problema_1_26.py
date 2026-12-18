"""Problema 1.26 (Alexander y Sadiku, 3.ª ed., sección 1.7): corriente, potencia y energía de una batería.

Una batería de 0.8 Ah y 6 V que se descarga por completo en 10 h, a corriente constante: I = capacidad/tiempo,
P = V·I y W = P·t.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_bat = 0.8 / 10.0  # A
    P = 6.0 * I_bat  # W
    return {'a) I [A]': I_bat, 'b) P [W]': P, 'c) W [kWh]': P * 10.0 / 1000.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
