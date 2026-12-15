"""Problema 13.86 (Alexander y Sadiku, 3.ª ed., sección 13.9): impedancia reflejada de una carga de 3 Ω.

2400 vueltas en el primario y 48 en el secundario, con una carga de 3 Ω: Z = ZL/n² con n = 48/2400 =
1/50.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 48 / 2400
    return {'Z reflejada [Ω]': 3 / n**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
