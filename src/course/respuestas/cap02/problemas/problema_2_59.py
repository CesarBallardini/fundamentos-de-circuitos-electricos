"""Problema 2.59 (Alexander y Sadiku, 3.ª ed., sección 2.8): tres lámparas en serie.

Figura 2.123: lámparas de 30, 40 y 50 W en serie con una fuente de 100 V. Tomando esas potencias como las que
absorben en este circuito, la fuente entrega 120 W = 100 V·I.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'I [A]': (30.0 + 40.0 + 50.0) / 100.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
