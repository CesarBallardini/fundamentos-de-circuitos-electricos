"""Problema 5.23 (Alexander y Sadiku, 3.ª ed., sección 5.4): inversor con un resistor de la entrada inversora a tierra.

Figura 5.61: inversor con R1 de entrada y Rf de realimentación; además, R2 va de la entrada inversora a
tierra. Como vn = vp = 0, R2 tiene 0 V entre sus extremos y no lleva corriente: la corriente de R1 pasa toda por
Rf y la ganancia es la del inversor. La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo/vs': r'$-\dfrac{R_f}{R_1}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
