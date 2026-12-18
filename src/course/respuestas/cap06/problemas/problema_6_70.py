"""Problema 6.70 (Alexander y Sadiku, 3.ª ed., sección 6.6): diseño de un integrador.

Integrador con un amplificador operacional y resistores de 100 kΩ o menos tal que vo = −50∫vi dt. Un integrador
inversor da vo = −(1/RC)∫vi dt: con R = 100 kΩ, C = 1/(50R). Es un diseño posible entre otros.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R = 100e3  # Ω
    return {'R [kΩ]': R / 1e3, 'C [µF]': 1 / (50 * R) * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
