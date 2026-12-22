"""Problema de práctica 2.8 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 43): corrientes y tensiones de dos lazos.

Figura 2.28: fuente de 5 V a la izquierda (+ arriba); resistor de 2 Ω arriba a la izquierda (v1, i1 hacia la
derecha); resistor de 8 Ω del nodo central a la línea inferior (v2, i2 hacia abajo); resistor de 4 Ω arriba a la
derecha (v3, i3 hacia la derecha); fuente de 3 V a la derecha con el + abajo, que deja el extremo derecho del
resistor de 4 Ω en −3 V. La LCK en el nodo central, (5 − v2)/2 = v2/8 + (v2 + 3)/4, da v2.

Respuesta del libro: v1 = 3 V, v2 = 2 V, v3 = 5 V, i1 = 1.5 A, i2 = 0.25 A, i3 = 1.25 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v2 = (5 / 2 - 3 / 4) / (1 / 2 + 1 / 8 + 1 / 4)  # V: LCK en el nodo central
    v1 = 5 - v2
    v3 = v2 + 3
    return {'v1 [V]': v1, 'v2 [V]': v2, 'v3 [V]': v3, 'i1 [A]': v1 / 2, 'i2 [A]': v2 / 8, 'i3 [A]': v3 / 4}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
