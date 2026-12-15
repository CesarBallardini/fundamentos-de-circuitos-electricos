"""Problema 1.39 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): costo de un televisor.

Un televisor de 600 W encendido 4 h, a 10 centavos el kWh. W = P·t y costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 600.0 * 4.0 / 1000.0  # kWh
    return {'W [kWh]': W, 'costo [centavos]': W * 10.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
