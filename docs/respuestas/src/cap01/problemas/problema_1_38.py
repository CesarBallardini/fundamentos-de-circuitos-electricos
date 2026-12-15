"""Problema 1.38 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía que entrega un motor de 10 hp.

Un motor de 10 hp (1 hp = 746 W) durante 30 min: W = P·t, en megajoules y en kilowatts-hora.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 10 * 746.0 * 30 * 60  # J
    return {'W [MJ]': W / 1e6, 'W [kWh]': W / (1000 * 3600.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
