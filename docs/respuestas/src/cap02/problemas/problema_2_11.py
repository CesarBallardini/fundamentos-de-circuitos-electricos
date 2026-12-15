"""Problema 2.11 (Alexander y Sadiku, 3.ª ed., sección 2.4): LTK en dos mallas.

Figura 2.75: dos mallas con un elemento central de 5 V (+ arriba). Malla izquierda: V1 (+ arriba) y, arriba,
1 V (+ a la izquierda); malla derecha: 2 V (+ a la izquierda) arriba y V2. La LTK en cada malla da V1 = 1 + 5 y
5 = 2 + V2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    V1 = 1.0 + 5.0  # malla izquierda
    V2 = 5.0 - 2.0  # malla derecha
    return {'V1 [V]': V1, 'V2 [V]': V2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
