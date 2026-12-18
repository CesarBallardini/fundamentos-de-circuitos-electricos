"""Problema 2.16 (Alexander y Sadiku, 3.ª ed., sección 2.4): una malla con dos fuentes.

Figura 2.80: dos fuentes de 9 V y 3 V, ambas con el + arriba, unidas por un resistor de 6 Ω arriba y otro de
2 Ω; Vo es la tensión de la unión de los resistores. La LTK en la única malla da i = (9 − 3)/(6 + 2) y Vo = 9 − 6i.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = (9.0 - 3.0) / (6.0 + 2.0)  # corriente de la malla, A
    return {'Vo [V]': 9.0 - 6.0 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
