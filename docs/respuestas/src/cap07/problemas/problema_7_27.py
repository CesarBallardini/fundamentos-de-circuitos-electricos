"""Problema 7.27 (Alexander y Sadiku, 3.ª ed., sección 7.4): una escalera escrita con escalones.

Figura 7.105: la señal vale 5 entre −1 y 0, 15 entre 0 y 1, −10 entre 1 y 2 y 5 desde t = 2. Cada salto de la
escalera es un escalón con la altura del salto: +5 en −1, +10 en 0, −25 en 1 y +15 en 2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'v(t) [V]': '$5u(t+1) + 10u(t) - 25u(t-1) + 15u(t-2)$',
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
