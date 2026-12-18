"""Problema 6.81 (Alexander y Sadiku, 3.ª ed., sección 6.6): computadora analógica para un oscilador forzado.

Computadora analógica para v'' + 5v = −2f(t), con C = 1 µF y condiciones iniciales nulas. Integrador A con
entradas f (peso 2) y v (peso 5): x = v'; integrador B con entrada x (peso 1): −v; un inversor da v, que vuelve
al integrador A. Cada resistor es R = 1/(peso·C). Es un diseño posible entre otros.
"""

import sys


def ohms(r):
    """Texto de una resistencia: «1 MΩ», «500 kΩ»."""
    return f'{r / 1e6:g} MΩ' if r >= 1e6 else f'{r / 1e3:g} kΩ'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 1e-6  # F
    return {
        'integrador A': f"f por {ohms(1 / (2 * C))} y v por {ohms(1 / (5 * C))}; C = 1 µF: da v'",
        'integrador B': f"v' por {ohms(1 / C)}; C = 1 µF: da −v",
        'inversor': f'{ohms(1 / C)} y {ohms(1 / C)}: da v',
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
