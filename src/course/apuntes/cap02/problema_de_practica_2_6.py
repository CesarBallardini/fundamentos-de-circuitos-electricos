"""Problema de práctica 2.6 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 41): LTK con una fuente controlada.

Figura 2.24: fuente de 35 V a la izquierda (+ arriba); resistor de 10 Ω arriba con vx (+ a la izquierda); fuente de
tensión controlada 2vx a la derecha (+ arriba); resistor de 5 Ω abajo con vo (+ a la izquierda). Con i horaria,
vx = 10i y vo = −5i; la LTK da −35 + vx + 2vx − vo = 0.

Respuesta del libro: vx = 10 V, vo = −5 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i = 35 / (10 + 2 * 10 + 5)  # A: −35 + 10i + 2·10i + 5i = 0
    return {'i [A]': i, 'vx [V]': 10 * i, 'vo [V]': -5 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
