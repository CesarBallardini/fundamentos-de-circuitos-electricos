"""Problema 6.78 (Alexander y Sadiku, 3.ª ed., sección 6.6): computadora analógica de segundo orden.

Computadora analógica para v'' + 2v' + v = 10 sen 2t con v(0) = 2 y v'(0) = 0 (C = 1 µF). Integrador A con
entradas 10 sen 2t, su propia salida x y −v (de un inversor), capacitor descargado: x' = −10 sen 2t − 2x + v, que
es la ecuación con x = −v'. Integrador B con entrada x y el capacitor precargado para que su salida empiece en
2 V: v. Cada resistor es R = 1/(peso·C). Es un diseño posible entre otros.
"""

import sys


def ohms(r):
    """Texto de una resistencia: «1 MΩ», «500 kΩ»."""
    return f'{r / 1e6:g} MΩ' if r >= 1e6 else f'{r / 1e3:g} kΩ'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 1e-6  # F
    r = {peso: 1 / (peso * C) for peso in (1, 2)}  # Ω
    return {
        'integrador A': (
            f'entradas 10 sen 2t por {ohms(r[1])}, x por {ohms(r[2])} y −v por {ohms(r[1])}; C = 1 µF; x(0) = 0'
        ),
        'integrador B': f'entrada x por {ohms(r[1])}; C = 1 µF; salida v con v(0) = 2 V',
        'inversor': f'{ohms(r[1])} y {ohms(r[1])}: da −v',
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
