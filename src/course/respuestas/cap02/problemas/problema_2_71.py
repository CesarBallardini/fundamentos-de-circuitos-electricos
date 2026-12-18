"""Problema 2.71 (Alexander y Sadiku, 3.ª ed., sección 2.8): la carga que toma 1 A.

Figura 2.131: Vs = 30 V con R1 = 20 Ω en serie con la carga RL; iL = 1 A. Ley de Ohm: RL = Vs/iL − R1.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'RL [Ω]': 30.0 / 1.0 - 20.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
