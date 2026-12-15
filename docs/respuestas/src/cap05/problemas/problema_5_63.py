"""Problema 5.63 (Alexander y Sadiku, 3.ª ed., sección 5.8): dos inversores entrelazados.

Figura 5.90: vi entra por R1 al primer inversor (R2 de realimentación propia y R3 desde la salida final vo) y
por R6 al segundo, que recibe además la salida vo1 del primero por R5 y tiene R4 de realimentación. Las LCK en
las dos entradas inversoras, a 0 V, son vi/R1 + vo1/R2 + vo/R3 = 0 y vo1/R5 + vi/R6 + vo/R4 = 0. La respuesta es
una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo/vi': r'$\dfrac{R_3R_4(R_2R_6-R_1R_5)}{R_1R_6(R_3R_5-R_2R_4)}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
