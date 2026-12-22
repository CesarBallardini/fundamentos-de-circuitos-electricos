"""Problema de práctica 2.7 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 42): LCK con una fuente controlada.

Figura 2.26: entre el nodo superior y la línea inferior, en paralelo, una fuente de 6 A que inyecta hacia arriba, un
resistor de 2 Ω por el que baja io, una fuente de corriente controlada io/4 que baja y un resistor de 8 Ω con vo
(+ arriba). La LCK en el nodo superior, con io = vo/2, da 6 = vo/2 + (vo/2)/4 + vo/8.

Respuesta del libro: vo = 8 V, io = 4 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vo = 6 / (1 / 2 + 1 / 8 + 1 / 8)  # V: 6 = vo/2 + vo/8 + vo/8
    return {'vo [V]': vo, 'io [A]': vo / 2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
