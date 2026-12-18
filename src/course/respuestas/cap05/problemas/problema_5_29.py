"""Problema 5.29 (Alexander y Sadiku, 3.ª ed., sección 5.5): la misma pareja de resistores delante y atrás.

Figura 5.67: un divisor R1–R2 lleva vi·R2/(R1 + R2) a la entrada no inversora, y la misma pareja (R1 de la
entrada inversora a tierra, R2 a la salida) fija la ganancia 1 + R2/R1. El producto se simplifica a R2/R1. La
respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo/vi': r'$\dfrac{R_2}{R_1}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
