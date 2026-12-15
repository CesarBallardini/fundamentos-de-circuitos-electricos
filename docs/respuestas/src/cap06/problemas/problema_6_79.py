"""Problema 6.79 (Alexander y Sadiku, 3.ª ed., sección 6.6): computadora analógica de primer orden.

Computadora analógica para y' + 4y = f(t) con y(0) = 1 V. Un integrador con entradas f (peso 1) y su propia
salida w (peso 4), C = 1 µF y w(0) = −1 V da w' = −f − 4w, es decir w = −y; un inversor de ganancia −1 da y. Cada
resistor es R = 1/(peso·C). Es un diseño posible entre otros.
"""

import sys


def ohms(r):
    """Texto de una resistencia: «1 MΩ», «500 kΩ»."""
    return f'{r / 1e6:g} MΩ' if r >= 1e6 else f'{r / 1e3:g} kΩ'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 1e-6  # F
    return {
        'integrador': f'f por {ohms(1 / (1 * C))} y w por {ohms(1 / (4 * C))}; C = 1 µF; w(0) = −1 V',
        'inversor': f'{ohms(1 / C)} y {ohms(1 / C)}: y = −w',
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
