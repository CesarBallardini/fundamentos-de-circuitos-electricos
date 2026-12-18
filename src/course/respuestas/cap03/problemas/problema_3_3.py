"""Problema 3.3 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un solo nodo con cuatro resistores.

Figura 3.52: un solo nodo vo, al que entran 10 A y del que salen 2 A, con 10, 20, 30 y 60 Ω a tierra (corrientes
I1 a I4). LCK: 10 − 2 = vo(1/10 + 1/20 + 1/30 + 1/60); después, la ley de Ohm en cada resistor.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo = (10 - 2) / (1 / 10 + 1 / 20 + 1 / 30 + 1 / 60)  # LCK en vo
    return {
        'I1 [A]': vo / 10,
        'I2 [A]': vo / 20,
        'I3 [A]': vo / 30,
        'I4 [A]': vo / 60,
        'vo [V]': vo,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
