"""Problema 2.79 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): el resistor de un sacapuntas.

Un sacapuntas de 240 mW y 6 V se alimenta con una batería de 9 V y un resistor Rx en serie. La corriente es
i = p/v = 40 mA y Rx toma los 3 V restantes.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = 0.240 / 6.0  # A
    return {'Rx [Ω]': (9.0 - 6.0) / i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
