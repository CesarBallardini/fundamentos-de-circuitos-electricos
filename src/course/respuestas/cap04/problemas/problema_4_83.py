"""Problema 4.83 (Alexander y Sadiku, 3.ª ed., sección 4.10): equivalente medido en dos terminales.

12 V a circuito abierto y 1.5 A en cortocircuito: VTh = voc y RTh = voc/isc.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'VTh [V]': 12.0, 'RTh [Ω]': 12.0 / 1.5}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
