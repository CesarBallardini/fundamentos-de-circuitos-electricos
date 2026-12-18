"""Problema 2.78 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un potenciómetro con el cursor a tierra.

Figura 2.137: vs, un resistor R en serie y, a la salida, un potenciómetro R cuyo cursor va a tierra, con αR
debajo del cursor. El cursor unido a tierra anula αR, y queda un divisor entre R y (1 − α)R:
vo/vs = (1 − α)/(2 − α). La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'vo/vs': r'$\dfrac{1-\alpha}{2-\alpha}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
