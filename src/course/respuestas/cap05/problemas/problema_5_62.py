"""Problema 5.62 (Alexander y Sadiku, 3.ª ed., sección 5.8): inversor, divisor y seguidor con realimentación global.

Figura 5.89: un inversor (R1 de entrada, R2 de realimentación, salida vo1) cuya salida pasa por el divisor
R3–R4 a un seguidor de salida vo; Rf vuelve de vo a la entrada inversora del primero. vo = vo1·R4/(R3 + R4) y la
LCK en la entrada inversora, a 0 V, da vi/R1 + vo1/R2 + vo/Rf = 0. La respuesta es una expresión; el programa la
escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo/vi': r'$-\dfrac{R_2R_4R_f}{R_1\left[(R_3+R_4)R_f+R_2R_4\right]}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
