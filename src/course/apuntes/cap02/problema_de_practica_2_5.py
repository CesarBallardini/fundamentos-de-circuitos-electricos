"""Problema de práctica 2.5 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 41): LTK en un solo lazo.

Figura 2.22: fuente de 10 V a la izquierda (+ arriba); resistor de 4 Ω arriba, con v1 (+ a la izquierda); fuente de
8 V a la derecha con el + abajo; resistor de 2 Ω abajo, con v2 (+ a la izquierda). Con la corriente i en sentido
horario, v1 = 4i y v2 = −2i (i recorre el resistor de 2 Ω de su − a su +); la LTK da −10 + v1 − 8 − v2 = 0.

Respuesta del libro: 12 V y −6 V (el enunciado pide vo y v2; la figura rotula v1 y v2).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i = (10 + 8) / (4 + 2)  # A: −10 + 4i − 8 + 2i = 0
    return {'i [A]': i, 'v1 [V]': 4 * i, 'v2 [V]': -2 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
