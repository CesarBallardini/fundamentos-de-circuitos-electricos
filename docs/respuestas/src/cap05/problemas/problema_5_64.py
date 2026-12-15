"""Problema 5.64 (Alexander y Sadiku, 3.ª ed., sección 5.8): dos inversores entrelazados, con conductancias.

Figura 5.91: vs entra por G1 al primer inversor (G de realimentación propia y G4 desde la salida final) y por
G2 al segundo, que recibe la salida del primero por G y tiene G3 de realimentación. Las LCK en las entradas
inversoras son G1vs + Gvo1 + G4vo = 0 y Gvo1 + G2vs + G3vo = 0; al restarlas, vo1 desaparece. La respuesta es
una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'vo/vs': r'$\dfrac{G_1-G_2}{G_3-G_4}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
