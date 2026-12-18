"""Problema 6.75 (Alexander y Sadiku, 3.ª ed., sección 6.6): diferenciador con una rampa.

Diferenciador con R = 250 kΩ y C = 10 µF (RC = 2.5 s); entrada en rampa de 12 mV/s. vo = −RC dvi/dt.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'vo [mV]': -250e3 * 10e-6 * 12}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
