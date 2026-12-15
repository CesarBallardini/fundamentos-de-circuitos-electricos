"""Problema 5.24 (Alexander y Sadiku, 3.ª ed., sección 5.4): puente a la entrada de un amplificador.

Figura 5.62: un puente R1–R2 (rama de arriba) y R3–R4 (rama de abajo) excitado por vs entre su vértice
izquierdo (tierra) y el derecho; el vértice superior va a la entrada inversora, con Rf a la salida, y el
inferior a la no inversora. Como no entra corriente al amplificador, vp = vs·R3/(R3 + R4); la LCK en el vértice
superior con vn = vp da vo = k·vs. La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    return {'k': (r'$\dfrac{R_3}{R_3+R_4}\left(1+\dfrac{R_f}{R_1}+' r'\dfrac{R_f}{R_2}\right)-\dfrac{R_f}{R_2}$')}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
