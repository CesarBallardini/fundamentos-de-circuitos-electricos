"""Problema 6.43 (Alexander y Sadiku, 3.ª ed., sección 6.4): energía almacenada en un inductor.

Inductor de 80 mH cuya corriente pasa de 0 a 60 mA. La energía que recibe es la almacenada al final,
w = Li²/2, porque parte de cero.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'w [mJ]': 0.5 * 80e-3 * 0.060**2 * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
