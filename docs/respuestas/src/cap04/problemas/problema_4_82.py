"""Problema 4.82 (Alexander y Sadiku, 3.ª ed., sección 4.10): batería cargada con 2 Ω.

Una batería da 20 A en cortocircuito y 12 V a circuito abierto: RTh = voc/isc; con una carga de 2 Ω,
i = 12/(RTh + 2) y p = 2i².
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    rth = 12.0 / 20.0  # voc/isc
    i = 12.0 / (rth + 2.0)
    return {'p [W]': 2.0 * i**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
