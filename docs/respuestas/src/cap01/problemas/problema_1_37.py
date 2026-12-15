"""Problema 1.37 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía para cargar una batería.

Cargar 40 Ah en una batería de 12 V: q = 40 Ah = 144 000 C y W = V·q.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    q = 40.0 * 3600.0  # C
    return {'W [J]': 12.0 * q}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
